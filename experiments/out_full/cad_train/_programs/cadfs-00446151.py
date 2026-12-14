import sand3d as s3d
LENGTH = 83.0
END_EXTENSION = 2.0
BASE_HEIGHT = 2.99
TRANSITION_HEIGHT = BASE_HEIGHT + 2.6
END_HEIGHT = 9.0
EXTRUSION_DEPTH = 12.0
profile = [(-2.0, 0.0), (0.0, 0.0), (83.0, 0.0), (85.0, 0.0), (85.0, 9.0), (81.0, 9.0), (83.0, TRANSITION_HEIGHT), (83.0, BASE_HEIGHT), (81.0, BASE_HEIGHT), (0.0, BASE_HEIGHT), (0.0, TRANSITION_HEIGHT), (2.0, 9.0), (-2.0, 9.0)]
part = s3d.extrude("ParametricExtrusion", s3d.poly(profile), EXTRUSION_DEPTH)
s3d.at(part, x=-41.5)