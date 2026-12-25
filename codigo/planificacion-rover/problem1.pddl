(define (problem rover-problem-1)
  (:domain rover-mineral)
  (:objects
    rover1 - rover
    loc1 loc2 loc3 loc4 loc5 - location
    rock1 rock2 - rock
  )
  (:init
    (at rover1 loc4)

    ; loc3 <-> loc1 bidireccional
    (connected loc3 loc1) (connected loc1 loc3)
    ; loc3 -> loc2 solo un sentido
    (connected loc3 loc2)
    ; loc2 -> loc4 solo un sentido
    (connected loc2 loc4)
    ; loc3 <-> loc4 bidireccional
    (connected loc3 loc4) (connected loc4 loc3)
    ; loc4 <-> loc5 bidireccional
    (connected loc4 loc5) (connected loc5 loc4)

    (rock-at rock1 loc1)
    (rock-at rock2 loc2)
    (has-sample rock1)
    (has-sample rock2)
    (lab-at loc5)
  )
  (:goal (and (analyzed rock1) (analyzed rock2)))
)
