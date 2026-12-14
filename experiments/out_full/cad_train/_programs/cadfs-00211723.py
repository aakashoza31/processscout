import sand3d as s3d

OUTER_RADIUS = 12.7
INNER_RADIUS = 9.652
SPOKE_HALF_WIDTH = 1.524
SPOKE_END = 11.07
THICKNESS = 3.048
CHAMFER_WIDTH = 0.762

rim = s3d.extrude("wheel", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(rim, 2 * INNER_RADIUS)
bars = s3d.extrude("spokes", s3d.rect(2 * SPOKE_END, 2 * SPOKE_HALF_WIDTH), THICKNESS, both=True)
bars = s3d.at(bars, z=THICKNESS / 2)
bar_y = s3d.at(s3d.copy(bars), rz=90)
s3d.join(rim, bars, bar_y)
s3d.chamfer(rim, CHAMFER_WIDTH, angle=30)