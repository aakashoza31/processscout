import sand3d as s3d

ARM_LENGTH = 80.0
BASE_WIDTH = 20.0
BASE_THICKNESS = 10.0
TAPER_WIDTH = 8.0
TAPER_LENGTH = 40.0
FILLET_RADIUS = 1.5
PIVOT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_EXTRUDE = 3.0
RIB_WIDTH = 2.0
RIB_SPACING = 10.0

lever = s3d.extrude("Lever", s3d.poly([(-40.0, -10.0), (0.0, -10.0), (40.0, -4.0), (40.0, 4.0), (0.0, 10.0), (-40.0, 10.0)]), BASE_THICKNESS)
s3d.fillet(lever, FILLET_RADIUS, edges="side")
s3d.hole(lever, PIVOT_HOLE_DIAMETER, on=(0.0, 0.0))
s3d.hole(lever, MOUNT_HOLE_DIAMETER, on=[(-15.0, 0.0), (15.0, 0.0)])