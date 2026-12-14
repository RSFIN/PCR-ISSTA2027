(* CASE C09 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C09.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_Conveyor
VAR_INPUT
    xStart    : BOOL;
    xStop     : BOOL;
    xEStop    : BOOL;
    xOverload : BOOL;
END_VAR
VAR_OUTPUT
    yRun   : BOOL;
    yFault : BOOL;
END_VAR
VAR
    tonDb : TON;
    tonRelease : TON;
    xPerm : BOOL;
END_VAR
    tonDb(IN := xStart AND NOT xStop, PT := T#200MS);
    tonRelease(IN := NOT xEStop, PT := T#2S);
    xPerm := tonDb.Q AND NOT xEStop AND NOT xOverload AND tonRelease.Q;
    yRun  := xPerm;
    yFault := xOverload OR xEStop;
END_FUNCTION_BLOCK
