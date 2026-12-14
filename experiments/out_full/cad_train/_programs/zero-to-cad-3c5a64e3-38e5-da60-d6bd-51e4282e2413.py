import sand3d as s3d

WIDTH = 20
LENGTH = 30
HEIGHT = 10
FILLET_RADIUS = 1

part = s3d.extrude("rounded_rectangular_prism", s3d.rect(WIDTH, LENGTH, r=FILLET_RADIUS), HEIGHT)