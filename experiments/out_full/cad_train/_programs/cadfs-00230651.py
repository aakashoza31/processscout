import sand3d as s3d
END_OFFSET = 25.4
END_RADIUS = 5.08
CENTER_RADIUS = 10.16
PIN_RADIUS = 2.54
ARM_DEPTH = 7.62
CENTER_EXTRA_DEPTH = 15.24
PIN_DEPTH = 20.32
CENTER_DEPTH = ARM_DEPTH + CENTER_EXTRA_DEPTH
arm = s3d.extrude("Capsule arm", s3d.slot(2 * (END_OFFSET + END_RADIUS), 2 * END_RADIUS), ARM_DEPTH)
boss = s3d.at(s3d.cylinder("Center boss", 2 * CENTER_RADIUS, CENTER_DEPTH), z=0)
pins = s3d.at(s3d.cylinder("End pin", 2 * PIN_RADIUS, PIN_DEPTH), on=s3d.ring(2, END_OFFSET, start=0, angle=180))
s3d.join(arm, boss, pins)