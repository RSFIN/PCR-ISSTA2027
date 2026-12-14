(* CASE C01 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C01.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_ConcAlarm
VAR_INPUT
    rConc    : REAL;
    xPurgeEn : BOOL;
END_VAR
VAR_OUTPUT
    yAlarm1 : BOOL;
    yAlarm2 : BOOL;
    yPurge  : BOOL;
END_VAR
    yAlarm1 := rConc > 30;
    yAlarm2 := rConc > 70;
    yPurge  := yAlarm2 AND xPurgeEn;
END_FUNCTION_BLOCK
