(* CASE C04 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C04.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_Stacker
VAR_INPUT
    xAuto      : BOOL;
    xManual    : BOOL;
    xZone      : BOOL;
    xPermit    : BOOL;
END_VAR
VAR_OUTPUT
    yLift     : BOOL;
    yPush     : BOOL;
    yClamp    : BOOL;
    yAlarm    : BOOL;
END_VAR
    yLift := xAuto AND xPermit AND xZone AND NOT xManual;
    yPush := xAuto AND xPermit AND xZone AND NOT xManual;
    yClamp := xAuto AND xPermit AND (xZone OR (xManual AND NOT xZone));
    yAlarm := NOT xZone;
END_FUNCTION_BLOCK
