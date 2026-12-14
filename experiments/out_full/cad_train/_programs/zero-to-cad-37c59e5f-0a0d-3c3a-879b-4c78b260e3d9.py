import sand3d as s3d

OVERALL_LENGTH = 80.0
ARM_THICKNESS = 10.0
CENTER_BOSS_DIAMETER = 20.0
CENTER_BOSS_HEIGHT = 12.0
CENTER_HOLE_DIAMETER = 12.0

cross = s3d.extrude("horizontal", s3d.rect(OVERALL_LENGTH, ARM_THICKNESS), ARM_THICKNESS, both=True)
vertical = s3d.extrude("vertical", s3d.rect(ARM_THICKNESS, OVERALL_LENGTH), ARM_THICKNESS, both=True)
s3d.join(cross, vertical)
boss = s3d.cylinder("boss", CENTER_BOSS_DIAMETER, CENTER_BOSS_HEIGHT)
s3d.join(cross, boss)
s3d.hole(cross, CENTER_HOLE_DIAMETER)
