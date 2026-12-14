(* CASE C17 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C17.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_Gate
VAR_INPUT
    xPart : BOOL;
END_VAR
VAR_OUTPUT
    yGate : BOOL;
END_VAR
VAR
    rtPart  : R_TRIG;
    tonHold : TON;
END_VAR
    rtPart(CLK := xPart);
    IF rtPart.Q THEN
        yGate := TRUE;
    END_IF;
    tonHold(IN := yGate, PT := T#800MS);
    IF tonHold.Q THEN
        yGate := FALSE;
    END_IF;
END_FUNCTION_BLOCK
