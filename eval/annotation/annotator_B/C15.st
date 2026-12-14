(* CASE C15 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C15.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_WeighSort
VAR_INPUT
    iWeight : INT;
    xFeed   : BOOL;
END_VAR
VAR_OUTPUT
    ySort   : BOOL;
    yReject : BOOL;
    yReady  : BOOL;
END_VAR
    yReady := xFeed;
    IF iWeight < 40 THEN
        ySort   := FALSE;
        yReject := TRUE;
    ELSIF iWeight > 60 THEN
        ySort   := FALSE;
        yReject := TRUE;
    ELSE
        ySort   := TRUE;
        yReject := FALSE;
    END_IF;
END_FUNCTION_BLOCK
