(* CASE C10 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C10.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_FanPurge
VAR_INPUT
    xFan : BOOL;
END_VAR
VAR_OUTPUT
    yFan : BOOL;
    yDamper : BOOL;
END_VAR
VAR
    tofPurge : TOF;
END_VAR
    yFan := xFan;
    tofPurge(IN := xFan, PT := T#6S);
    yDamper := tofPurge.Q;
END_FUNCTION_BLOCK
