import sand3d as s3d

OUTER = 30
INNER = 24
HEIGHT = 10

frame = s3d.extrude("Square frame", s3d.rect(OUTER, OUTER), HEIGHT)
s3d.pocket(frame, s3d.rect(INNER, INNER), depth=HEIGHT)
