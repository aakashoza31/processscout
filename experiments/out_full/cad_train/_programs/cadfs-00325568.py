import sand3d as s3d

RADIUS = 2.3876
HEIGHT = 12.7
TOP_FILLET_RADIUS = 2.032

body = s3d.cylinder("RoundedCylinder", RADIUS * 2, HEIGHT)
s3d.fillet(body, TOP_FILLET_RADIUS, edges="top")