(* CASE C20 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C20.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_Tank
VAR_INPUT
    iLevel : INT;
    xReset : BOOL;
END_VAR
VAR_OUTPUT
    yPump  : BOOL;
    yAlarm : BOOL;
END_VAR
    yPump  := TRUE;
    yAlarm := FALSE;
    IF iLevel <= 10 THEN
        yPump  := FALSE;
        yAlarm := TRUE;
    END_IF;
    IF iLevel >= 90 THEN
        yPump  := FALSE;
        yAlarm := FALSE;
    END_IF;
END_FUNCTION_BLOCK
