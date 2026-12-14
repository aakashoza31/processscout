import sand3d as s3d
BLADE_SPAN = 70.0
BLADE_CHORD = 40.0
BLADE_THICKNESS = 5.0
ROOT_CHAMFER = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
profile = s3d.poly([(0, 0), s3d.spline([(0, 0), (2.0, BLADE_SPAN * 0.2), (1.0, BLADE_SPAN * 0.5), (0, BLADE_SPAN)]), (BLADE_CHORD, BLADE_SPAN), (BLADE_CHORD, 0)])
blade = s3d.extrude("Blade", profile, BLADE_THICKNESS)
s3d.chamfer(blade, ROOT_CHAMFER, edges="top bottom")
s3d.hole(blade, MOUNT_HOLE_DIAMETER, on=(BLADE_CHORD - MOUNT_HOLE_OFFSET, BLADE_SPAN / 2))