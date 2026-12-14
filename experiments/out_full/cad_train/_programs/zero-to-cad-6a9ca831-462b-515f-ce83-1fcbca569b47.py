import sand3d as s3d

CYLINDER_DIAMETER = 30.0
CYLINDER_LENGTH = 80.0
GAP_WIDTH = 5.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 12.0
CHAMFER_SIZE = 1.0

radius = CYLINDER_DIAMETER / 2
offset = radius - GAP_WIDTH / 2
groove_radius = radius - GROOVE_DEPTH
groove_center = CYLINDER_LENGTH / 2
groove_start = groove_center - GROOVE_WIDTH / 2
base = s3d.cylinder("SplitHydraulicFitting", CYLINDER_DIAMETER, CYLINDER_LENGTH)
splitter = s3d.at(s3d.box("splitter", GAP_WIDTH, CYLINDER_DIAMETER, CYLINDER_LENGTH + 2), x=offset, z=-1)
s3d.cut(base, splitter)
groove = s3d.at(s3d.cylinder("groove_cutter", groove_radius * 2, GROOVE_WIDTH), z=groove_start)
s3d.cut(base, groove)
s3d.chamfer(base, CHAMFER_SIZE)