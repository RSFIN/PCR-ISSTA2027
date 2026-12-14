(* CASE C06 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C06.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_PulseStretch
VAR_INPUT
    xTrig  : BOOL;
    xInh   : BOOL;
END_VAR
VAR_OUTPUT
    yPulse : BOOL;
    yBusy  : BOOL;
    yFault : BOOL;
END_VAR
VAR
    rtTrig   : R_TRIG;
    tonPulse : TON;
END_VAR
    rtTrig(CLK := xTrig);
    IF rtTrig.Q THEN
        yPulse := TRUE;
    END_IF;
    tonPulse(IN := yPulse, PT := T#400MS);
    IF tonPulse.Q THEN
        yPulse := FALSE;
    END_IF;
    yBusy  := yPulse AND NOT xInh;
    yFault := xInh AND NOT yPulse;
END_FUNCTION_BLOCK
