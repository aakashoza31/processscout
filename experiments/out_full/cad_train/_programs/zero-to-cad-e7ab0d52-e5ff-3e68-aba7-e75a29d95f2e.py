import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 6.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 6.0
PIVOT_HOLE_DIA = 8.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 2.0
FILLET_RADIUS = 0.5

base = s3d.at(s3d.extrude("LeverArm", s3d.rect(ARM_WIDTH, ARM_THICKNESS, chamfer=CHAMFER_DIST), ARM_LENGTH), x=-RIB_HEIGHT / 2)
groove = s3d.at(s3d.box("GrooveCutter", GROOVE_DEPTH, ARM_LENGTH, GROOVE_WIDTH / 2), x=ARM_WIDTH / 2 - GROOVE_DEPTH / 2 - RIB_HEIGHT / 2, y=0, z=0)
s3d.cut(base, groove)
holes = s3d.cylinder("HoleTool", PIVOT_HOLE_DIA, ARM_WIDTH + 2 * CHAMFER_DIST)
holes = s3d.at(holes, x=-(ARM_WIDTH + 2 * CHAMFER_DIST) / 2, y=0, z=ARM_LENGTH / 2, ry=90)
s3d.cut(base, holes)
mount = s3d.cylinder("MountTool", MOUNT_HOLE_DIA, ARM_WIDTH + 2 * CHAMFER_DIST)
mount = s3d.at(mount, x=-(ARM_WIDTH + 2 * CHAMFER_DIST) / 2, y=0, z=ARM_LENGTH * 0.25, ry=90)
s3d.cut(base, mount)
mount2 = s3d.cylinder("MountTool2", MOUNT_HOLE_DIA, ARM_WIDTH + 2 * CHAMFER_DIST)
mount2 = s3d.at(mount2, x=-(ARM_WIDTH + 2 * CHAMFER_DIST) / 2, y=0, z=ARM_LENGTH * 0.75, ry=90)
s3d.cut(base, mount2)
rib = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, RIB_LENGTH), x=ARM_WIDTH / 2 + RIB_HEIGHT / 2 - RIB_HEIGHT / 2, y=0, z=ARM_LENGTH / 2 - RIB_LENGTH / 2)
s3d.join(base, rib)