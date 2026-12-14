(* CASE C03 --- implement the change order in order.md.
   Keep the FUNCTION_BLOCK name and VAR_INPUT / VAR_OUTPUT unchanged.
   Save your answer as intake/<your-name>/C03.st
   Do not add features the order does not ask for. *)

FUNCTION_BLOCK FB_PackIndex
VAR_INPUT
    xAuto      : BOOL;
    xManual    : BOOL;
    xFilm      : BOOL;
    xPermit    : BOOL;
END_VAR
VAR_OUTPUT
    ySeal     : BOOL;
    yCut      : BOOL;
    yIndex    : BOOL;
    yAlarm    : BOOL;
END_VAR
    ySeal := xAuto AND xPermit AND xFilm AND NOT xManual;
    yCut := xAuto AND xPermit AND xFilm AND NOT xManual;
    yIndex := xAuto AND xPermit AND (xFilm OR (xManual AND NOT xFilm));
    yAlarm := NOT xFilm;
END_FUNCTION_BLOCK
