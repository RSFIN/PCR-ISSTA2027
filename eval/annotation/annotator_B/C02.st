(* CASE C02 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C02.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_Compressor
VAR_INPUT
    xAuto      : BOOL;
    xManual    : BOOL;
    xOil       : BOOL;
    xPress     : BOOL;
END_VAR
VAR_OUTPUT
    yLoad      : BOOL;
    yBlow      : BOOL;
    yUnload    : BOOL;
    yAlarm     : BOOL;
END_VAR
    yLoad := xAuto AND xPress AND xOil AND NOT xManual;
    yBlow := xAuto AND xPress AND xOil AND NOT xManual;
    yUnload := xAuto AND xPress AND (xOil OR (xManual AND NOT xOil));
    yAlarm := NOT xOil;
END_FUNCTION_BLOCK
