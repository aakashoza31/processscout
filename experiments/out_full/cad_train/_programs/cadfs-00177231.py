import sand3d as s3d
WIDTH = 2.0 * 13.84
HEIGHT = 2.0 * 13.13
DEPTH = 25.4
DRAFT_ANGLE = 3.0

body = s3d.extrude("DraftedExtrusion", s3d.rect(WIDTH, HEIGHT), DEPTH, taper=-DRAFT_ANGLE)