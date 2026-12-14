(* CASE C16 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C16.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_ConveyorStartConfirm
VAR_INPUT
    xStart : BOOL;
END_VAR
VAR_OUTPUT
    yReady : BOOL;
END_VAR
VAR
    tonConfirm : TON;
END_VAR
    tonConfirm(IN := xStart, PT := T#300MS);
    yReady := tonConfirm.Q;
END_FUNCTION_BLOCK
