import sand3d as s3d

PART_WIDTH = 127.0
PART_HEIGHT = 152.4
PART_DEPTH = 25.4
EXTRUSION_TOTAL = 2.0 * PART_DEPTH

part = s3d.box("Part", PART_WIDTH, PART_HEIGHT, EXTRUSION_TOTAL)
# Slot outline points are the source sketch coordinates translated to the block centre.
slot_profile = s3d.poly([
    s3d.arc(center=(32.38, -28.64), r=9.49, start=-90, end=90),
    (32.38, -19.15),
    s3d.arc(center=(-28.81, -28.64), r=13.76, start=90, end=270),
    (-28.81, -42.40),
])
slot = s3d.extrude("ThroughSlot", slot_profile, 2 * EXTRUSION_TOTAL, both=True)
s3d.cut(part, slot)