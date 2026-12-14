(* CASE C07 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C07.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_SocGuard
VAR_INPUT
    rSoc : REAL;
END_VAR
VAR_OUTPUT
    yCharge    : BOOL;
    yDischarge : BOOL;
    yWarn      : BOOL;
END_VAR
    IF rSoc < 30 THEN
        yCharge    := TRUE;
        yDischarge := FALSE;
        yWarn      := TRUE;
    ELSIF rSoc > 80 THEN
        yCharge    := FALSE;
        yDischarge := FALSE;
        yWarn      := TRUE;
    ELSE
        yCharge    := FALSE;
        yDischarge := TRUE;
        yWarn      := FALSE;
    END_IF;
END_FUNCTION_BLOCK
