import sand3d as s3d

CRANK_RADIUS = 40
ARM_THICKNESS = 12
HUB_RADIUS = 15
HUB_THICKNESS = 10
POCKET_RADIUS = 6
RELIEF_RADIUS = 1
MOUNT_HOLE_DIA = 5

hub = s3d.tube("Outer rim", CRANK_RADIUS * 2, HUB_RADIUS * 2, HUB_THICKNESS)
hub = s3d.transform(hub, rx=90, y=0, z=CRANK_RADIUS)
s3d.hole(hub, MOUNT_HOLE_DIA, on=[s3d.Frame((CRANK_RADIUS / 2, 0, CRANK_RADIUS), normal=(0, 1, 0)), s3d.Frame((-CRANK_RADIUS / 2, 0, CRANK_RADIUS), normal=(0, 1, 0))])
rib = s3d.box("Reinforcing rib", 5, 10, ARM_THICKNESS / 2)
rib = s3d.at(rib, x=CRANK_RADIUS / 2, y=15, z=CRANK_RADIUS)
rib = s3d.transform(rib, y=-10)
s3d.join(hub, rib)