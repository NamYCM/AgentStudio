export function planDispatch(input) {
  const fail = message => { throw new Error(message); };
  const str = (v, label) => {
    if (typeof v !== "string" || !v.trim() || v !== v.trim()) fail("Invalid " + label);
    return v;
  };
  const list = (v, label) => {
    if (!Array.isArray(v)) fail("Expected array: " + label);
    return v;
  };
  const strings = (v, label) => {
    const result = list(v,label).map(x=>str(x,label));
    if (new Set(result).size !== result.length) fail("Duplicate " + label);
    return result;
  };
  const bool = (v,label) => { if (typeof v !== "boolean") fail("Expected boolean: "+label); return v; };
  if (!input || typeof input !== "object" || Array.isArray(input)) fail("Expected a snapshot object");
  const free=input.hostFreeSlots;
  if (!Number.isInteger(free) || free<0) fail("hostFreeSlots must be a nonnegative integer");
  const active=list(input.activeWorkers,"activeWorkers").map(w=>({
    id:str(w.id,"worker id"),
    ticketId:str(w.ticketId,"active ticketId"),
    resources:strings(w.resources,"active resources")
  }));
  if (new Set(active.map(w=>w.id)).size!==active.length) fail("Duplicate active worker ID");
  const accepted=new Set(strings(input.acceptedTickets,"acceptedTickets"));
  const events=strings(input.pendingEvents,"pendingEvents");
  const localWork=bool(input.controllerActionPending,"controllerActionPending");
  const owner=bool(input.ownerQuestionPending,"ownerQuestionPending");
  const uncertain=bool(input.ownershipUncertain,"ownershipUncertain");
  const candidates=list(input.candidates,"candidates").map(c=>({
    id:str(c.id,"assignment id"),
    ticketId:str(c.ticketId,"candidate ticketId"),
    blockedBy:strings(c.blockedBy,"blockedBy"),
    resources:strings(c.resources,"candidate resources"),
    authorized:bool(c.authorized,"authorized"),
    inputsReady:bool(c.inputsReady,"inputsReady")
  }));
  if (new Set(candidates.map(c=>c.id)).size!==candidates.length) fail("Duplicate candidate ID");
  if (new Set(candidates.map(c=>c.ticketId)).size!==candidates.length) fail("Supply only the current role per ticket");
  const slots=Math.max(0,Math.min(3-active.length,free));
  if (uncertain) return {action:"RECONCILE",reason:"Explicit unresolved ownership or host failure",dispatch:[],slots};
  if (events.length || localWork) return {action:"HANDLE_EVENT",dispatch:[],slots,events};
  const occupiedTickets=new Set(active.map(w=>w.ticketId));
  const occupiedResources=new Set(active.flatMap(w=>w.resources));
  const dispatch=[],deferred=[];
  for (const c of candidates) {
    let reason=null;
    if (!c.authorized) reason="not authorized";
    else if (occupiedTickets.has(c.ticketId)) reason="active or selected worker on ticket";
    else if (accepted.has(c.ticketId)) reason="already accepted";
    else if (!c.blockedBy.every(id=>accepted.has(id))) reason="unaccepted prerequisite";
    else if (!c.inputsReady) reason="role inputs unavailable";
    else if (c.resources.some(r=>occupiedResources.has(r))) reason="exclusive resource conflict";
    else if (dispatch.length>=slots) reason="capacity";
    if (reason) { deferred.push({id:c.id,reason}); continue; }
    dispatch.push(c.id);
    occupiedTickets.add(c.ticketId);
    c.resources.forEach(r=>occupiedResources.add(r));
  }
  const afterBatch=owner?"ASK_OWNER":active.length+dispatch.length>0?"YIELD":"STOP";
  if (dispatch.length) return {action:"DISPATCH",dispatch,afterBatch,slots,deferred};
  return {action:afterBatch,dispatch,slots,deferred};
}
