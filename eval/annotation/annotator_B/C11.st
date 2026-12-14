(* CASE C11 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C11.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_Indexer
VAR_INPUT
    xPart : BOOL;
END_VAR
VAR_OUTPUT
    yIndex : BOOL;
    yReady : BOOL;
END_VAR
VAR
    rtPart  : R_TRIG;
    tonReady : TON;
END_VAR
    rtPart(CLK := xPart);
    IF rtPart.Q THEN
        yIndex := NOT yIndex;
    END_IF;
    tonReady(IN := yIndex, PT := T#2S);
    yReady := tonReady.Q;
END_FUNCTION_BLOCK
