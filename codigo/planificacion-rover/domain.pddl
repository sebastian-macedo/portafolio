(define (domain rover-mineral)
  (:requirements :strips :typing)
  (:types rover location rock)

  (:predicates
    (at ?r - rover ?l - location)
    (connected ?from - location ?to - location)
    (rock-at ?rk - rock ?l - location)
    (has-sample ?rk - rock)
    (carrying ?r - rover ?rk - rock)
    (analyzed ?rk - rock)
    (lab-at ?l - location)
  )

  (:action move
    :parameters (?r - rover ?from - location ?to - location)
    :precondition (and (at ?r ?from) (connected ?from ?to))
    :effect (and (not (at ?r ?from)) (at ?r ?to))
  )

  (:action pick-up
    :parameters (?r - rover ?rk - rock ?l - location)
    :precondition (and (at ?r ?l) (rock-at ?rk ?l) (has-sample ?rk))
    :effect (and (not (rock-at ?rk ?l)) (carrying ?r ?rk))
  )

  (:action deliver
    :parameters (?r - rover ?rk - rock ?l - location)
    :precondition (and (at ?r ?l) (lab-at ?l) (carrying ?r ?rk))
    :effect (and (not (carrying ?r ?rk)) (analyzed ?rk))
  )
)
