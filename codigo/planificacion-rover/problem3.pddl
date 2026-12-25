(define (problem rover-problem-3)
  (:domain rover-mineral)
  (:objects
    rover1 - rover
    loc1 loc2 loc3 loc4 loc5 loc6 - location
    rock1 rock2 rock3 - rock
  )
  (:init
    ; el rover ahora arranca en loc1, lejos del laboratorio
    (at rover1 loc1)

    (connected loc3 loc1) (connected loc1 loc3)
    (connected loc3 loc2)
    (connected loc2 loc4)
    (connected loc3 loc4) (connected loc4 loc3)
    (connected loc4 loc5) (connected loc5 loc4)
    (connected loc4 loc6) (connected loc6 loc4)
    ; camino extra, un solo sentido, loc5 -> loc6 (atajo)
    (connected loc5 loc6)

    (rock-at rock1 loc1)
    (rock-at rock2 loc2)
    (rock-at rock3 loc6)
    (has-sample rock1)
    (has-sample rock2)
    (has-sample rock3)

    (lab-at loc5)
    (lab-at loc6)
  )
  (:goal (and (analyzed rock1) (analyzed rock2) (analyzed rock3)))
)
