import sand3d as s3d

UNIT = 25.4
HALF = UNIT / 2

cross = s3d.box("center", UNIT, UNIT, UNIT)
arm = s3d.box("arm", UNIT, UNIT, UNIT)
arms = s3d.at(arm, on=[s3d.Frame((UNIT, 0, 0)), s3d.Frame((-UNIT, 0, 0)), s3d.Frame((0, UNIT, 0)), s3d.Frame((0, -UNIT, 0)), s3d.Frame((0, 0, UNIT)), s3d.Frame((0, 0, -UNIT))])
s3d.join(cross, arms)
s3d.at(cross, z=UNIT)
