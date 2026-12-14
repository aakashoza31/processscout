import sand3d as s3d


def crank_linkage():
    wheel_carrier = wheel_carrier_body()
    link_carrier = crank_arm(wheel_carrier, "link_carrier", x=0.3, y=-0.5, z=20, rx=90, ry=70.27, rz=180)
    pin_carrier = crank_pin(link_carrier, "pin_carrier", y=15.7, z=2, ry=90, rz=111.46)
    return s3d.assembly("crank_linkage", wheel_carrier, link_carrier, pin_carrier)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_carrier = s3d.at(link_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", link_carrier, frame, kind="continuous")
    return link_carrier


def crank_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    pin_carrier = s3d.at(pin_carrier_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", pin_carrier, frame, kind="prismatic", range=(-20.1, 4.8))
    s3d.joint(f"{name}_spin", pin_carrier, frame_2, kind="continuous")
    return pin_carrier


def wheel_carrier_body():
    drive_wheel_piece = s3d.transform(drive_wheel("drive_wheel_piece"), x=0.3, y=3.5, z=20, rx=0, ry=0, rz=0)
    return s3d.group("wheel_carrier", drive_wheel_piece)


def link_carrier_body(name):
    link_carrier_piece = s3d.transform(slotted_link(f"{name}_piece"), x=0, y=7.5, z=1, rx=-90, ry=0, rz=0)
    return s3d.group(name, link_carrier_piece)


def pin_carrier_body(name):
    pin_carrier_piece = s3d.transform(cross_pin(f"{name}_piece"), x=0, y=0, z=-3.5, rx=90, ry=0, rz=0)
    return s3d.group(name, pin_carrier_piece)


def cross_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.0), 7.0, both=True), rx=90)


def drive_wheel(
    name,
    diameter=40,
    thickness=4,
    groove_outer=33.73,
    groove_inner=29.73,
    small_d=13.16,
    small_pitch=20,
    recess_depth=3,
):
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    groove = s3d.at(s3d.tube("groove", groove_outer, groove_inner, recess_depth), z=-0.5)
    s3d.cut(wheel, groove)
    return s3d.at(wheel, rx=90)


def slotted_link(name, width=10, thickness=2, length=25, bore_d=2, slot_pitch=8):
    end_pitch = length - width
    plate = s3d.extrude(name, s3d.slot(length, width), thickness, both=True)
    plate = s3d.at(plate, rz=90)
    plate = link_openings(plate, bore_d, slot_pitch, end_pitch / 2)
    return s3d.transform(plate, rx=90)


def link_openings(plate, diameter, slot_pitch, end_height):
    s3d.hole(plate, diameter, on=plate.face("top").move(y=-end_height))
    slot_frame = plate.face("top").move(y=end_height - slot_pitch / 2).turn(rz=90)
    return s3d.pocket(plate, s3d.slot(slot_pitch + diameter, diameter), on=slot_frame)
