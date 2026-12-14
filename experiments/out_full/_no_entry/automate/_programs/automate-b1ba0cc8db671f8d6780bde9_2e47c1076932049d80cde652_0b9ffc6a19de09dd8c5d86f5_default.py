import math
import sand3d as s3d


def rotary_wheel_assembly():
    wheel_housing = wheel_housing_body()
    sliding_pin = pin(wheel_housing, "sliding_pin", x=-45.02, y=0.16, z=39.28, rx=90, rz=90)
    return s3d.assembly("rotary_wheel_assembly", wheel_housing, sliding_pin)


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    sliding_pin = s3d.at(sliding_pin_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", sliding_pin, frame, kind="prismatic", range=(-3.2, 93.2))
    s3d.joint(f"{name}_spin", sliding_pin, frame_2, kind="continuous")
    return sliding_pin


def wheel_housing_body():
    rotary_wheel_piece = s3d.transform(rotary_wheel("rotary_wheel_piece"), x=-0.02, y=-0.04, z=22.17, rx=0, ry=0, rz=0)
    guide_block_piece = s3d.transform(guide_block("guide_block_piece"), x=-45.02, y=2.06, z=39.28, rx=0, ry=0, rz=0)
    locking_pin_2 = s3d.transform(locking_pin("locking_pin_2"), x=-14.7, y=17.8, z=7.9, rx=0, ry=0, rz=0)
    return s3d.group("wheel_housing", rotary_wheel_piece, guide_block_piece, locking_pin_2)


def sliding_pin_body(name):
    piece = s3d.transform(locking_pin(f"{name}_piece"), x=0, y=0, z=-1.94, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def locking_pin(name, shaft_d=2.5, shaft_l=4, head_d=3.6, head_l=1, fillet_r=1.45, recess_d=1.5, recess_depth=0.4):
    shaft = s3d.transform(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=head_l / 2)
    radial_center = head_d / 2 - fillet_r
    axial_center = math.sqrt(fillet_r**2 - (shaft_d / 2 - radial_center) ** 2)
    start_angle = math.degrees(math.atan2(-axial_center, shaft_d / 2 - radial_center))
    end_angle = math.degrees(math.asin((head_l - axial_center) / fillet_r))
    outline = s3d.poly(
        [
            (0, 0),
            (shaft_d / 2, 0),
            s3d.arc(center=(radial_center, axial_center), r=fillet_r, start=start_angle, end=end_angle),
            (0, head_l),
        ]
    )
    head = s3d.revolve(name + "_head", outline)
    s3d.hole(head, recess_d, depth=recess_depth, on=head.face("+Z"))
    head = s3d.transform(head, rx=90, y=-(shaft_l - head_l) / 2)
    return s3d.join(shaft, head)


def rotary_wheel(
    name,
    diameter=100,
    hub_diameter=80,
    thickness=44.24,
    bore_diameter=27,
    rim_height=12.94,
    hub_length=12.77,
    notch_radius=37.09,
    notch_flat=4,
    slot_width=12,
    slot_depth=8,
    small_bore=8,
    middle_bore=18,
    step_z=3.29,
    middle_z=9.18,
    recess_z=19.53,
    recess_d=40.59,
    mouth_d=45.29,
    blend=5,
):
    bottom = -thickness / 2
    top = thickness / 2
    cone_top = top - rim_height
    hub_top = bottom + hub_length
    wheel = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (hub_diameter / 2, bottom),
                (hub_diameter / 2, hub_top),
                s3d.arc(center=(hub_diameter / 2 + blend, hub_top), r=blend, start=180, end=150),
                (diameter / 2, cone_top),
                (diameter / 2, top),
                (0, top),
            ]
        ),
    )
    wheel = rim_notches(wheel, diameter, notch_radius, notch_flat, top, hub_top)
    wheel = s3d.hole(wheel, small_bore)
    wheel = s3d.hole(wheel, bore_diameter, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)), depth=step_z - bottom)
    wheel = s3d.hole(wheel, middle_bore, on=s3d.Frame((0, 0, top)), depth=top - middle_z)
    wheel = s3d.hole(wheel, recess_d, on=s3d.Frame((0, 0, top)), depth=top - recess_z, csk=(mouth_d, 84.54))
    slot = s3d.at(s3d.extrude("bottom_slot", s3d.rect(slot_width, diameter), slot_depth), z=bottom)
    wheel = s3d.cut(wheel, slot)
    return cross_drills(wheel, diameter, notch_flat, top, blend)


def rim_notches(ob, diameter, radius, flat, top, bottom, count=8):
    far_y = flat + (diameter - radius) * math.tan(math.radians(90 - 180 / count))
    profile = s3d.poly([(radius, 0), (diameter, 0), (diameter, far_y), (radius, flat)])
    tool = s3d.at(s3d.extrude("rim_notch", profile, top - bottom), z=bottom)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(count, 0)))


def cross_drills(ob, diameter, flat, top, offset, radial_d=1.5, cross_d=2.5, radial_depth=20.39, cross_depth=21.02):
    ob = s3d.hole(
        ob, cross_d, on=s3d.Frame((-diameter / 2 + offset, 0, top - offset), normal=(0, -1, 0)), depth=cross_depth
    )
    ob = s3d.hole(
        ob, radial_d, on=s3d.Frame((-diameter / 2, flat, top - 2 * offset), normal=(-1, 0, 0)), depth=radial_depth
    )
    return ob


def guide_block(
    name,
    width=10,
    depth=3.8,
    height=10,
    bore_d=2.5,
    corner=0.8,
    front_d=3.5,
    back_d=3.3,
    front_angle=26.57,
    back_angle=11.31,
):
    plate = s3d.extrude(name, s3d.rect(width, height, r=corner), depth, both=True)
    plate = countersunk_bore(plate, bore_d, front_d, back_d, front_angle, back_angle)
    return s3d.transform(plate, rx=90)


def countersunk_bore(ob, diameter, front_d, back_d, front_angle, back_angle):
    ob = s3d.hole(ob, diameter, on=ob.face("top"), csk=(front_d, 2 * front_angle))
    return s3d.hole(ob, diameter, on=ob.face("bottom"), csk=(back_d, 2 * back_angle))
