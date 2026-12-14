import sand3d as s3d


def adjustable_plate_mount():
    fixed_support = fixed_support_body()
    sliding_carrier = carrier(
        fixed_support, "sliding_carrier", x=24.08, y=42.12, z=53.14, rx=88.65, ry=16.36, rz=150.59
    )
    return s3d.assembly("adjustable_plate_mount", fixed_support, sliding_carrier)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carrier = s3d.at(sliding_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carrier, frame, kind="prismatic", range=(-90.3, 0))
    return sliding_carrier


def fixed_support_body():
    backing_plate_piece = s3d.transform(
        backing_plate("backing_plate_piece"), x=-31.91, y=-63.73, z=51.14, rx=-16.37, ry=-1.3, rz=60.97
    )
    return s3d.group("fixed_support", backing_plate_piece)


def sliding_carrier_body(name):
    sliding_carrier_piece = s3d.transform(slotted_plate(f"{name}_piece"), x=5, y=0, z=-4.43, rx=0, ry=-90, rz=90)
    return s3d.group(name, sliding_carrier_piece)


def backing_plate(name):
    return s3d.extrude(name, s3d.rect(150.0, 5.0), 100.0, both=True)


def slotted_plate(name, w=200, t=10, h=100):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    cutter = s3d.extrude("slot_tool", s3d.slot(40, 11), t, both=True)
    cutter = s3d.at(cutter, x=70, rx=90)
    tools = s3d.at(cutter, on=s3d.grid(1, 3, 0, 30))
    return s3d.cut(plate, tools)
