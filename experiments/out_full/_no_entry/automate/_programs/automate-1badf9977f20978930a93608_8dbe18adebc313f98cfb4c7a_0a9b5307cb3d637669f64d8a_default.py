import sand3d as s3d


def rotary_fixture():
    hub = hub_body()
    flange = spinning_flange(hub, "flange", x=-0.04, y=0.01, z=19.04, rx=180)
    return s3d.assembly("rotary_fixture", hub, flange)


def spinning_flange(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    flange = s3d.at(flange_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", flange, frame, kind="continuous")
    return flange


def hub_body():
    central_hub_piece = s3d.transform(central_hub("central_hub"), x=-0.04, y=0.01, z=31.74, rx=0, ry=0, rz=0)
    return s3d.group("hub", central_hub_piece)


def flange_body(name):
    flange_piece = s3d.transform(slotted_flange(f"{name}_piece"), x=0, y=0, z=9.52, rx=0, ry=0, rz=0)
    return s3d.group(name, flange_piece)


def central_hub(name):
    return s3d.at(s3d.extrude(name, s3d.circle(152.4), 25.4, both=True))


def slotted_flange(name, diameter=228.6, thickness=19.05, slot_width=38.1, slot_inner=78.74):
    radius = diameter / 2
    slot_length = radius - slot_inner + 2
    slot_center = (radius + slot_inner) / 2
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    cutter = s3d.at(s3d.extrude("notch", s3d.rect(slot_width, slot_length), thickness + 2, both=True), y=slot_center)
    bottom = s3d.transform(s3d.copy(cutter), rz=180)
    left = s3d.transform(s3d.copy(cutter), rz=90)
    right = s3d.transform(s3d.copy(cutter), rz=270)
    s3d.cut(plate, cutter, bottom, left, right)
    return plate
