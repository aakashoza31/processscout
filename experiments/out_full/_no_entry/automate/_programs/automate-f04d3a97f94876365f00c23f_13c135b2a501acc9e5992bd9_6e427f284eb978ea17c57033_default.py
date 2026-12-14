import math
import sand3d as s3d


def double_cup_tray():
    first_cup = first_cup_body()
    serving_tray = cup_holder(first_cup, "serving_tray", x=75.52, y=7.49, z=11.96)
    second_cup = mug(serving_tray, "second_cup", x=-130)
    return s3d.assembly("double_cup_tray", first_cup, serving_tray, second_cup)


def cup_holder(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    serving_tray = s3d.at(serving_tray_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", serving_tray, frame, kind="continuous")
    return serving_tray


def mug(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    second_cup = s3d.at(second_cup_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", second_cup, frame, kind="continuous")
    return second_cup


def first_cup_body():
    cup_1 = cup("cup_1")
    return s3d.group("first_cup", s3d.transform(cup_1, x=86.98, y=7.49, z=55.96))


def serving_tray_body(name):
    serving_tray_piece = cup_tray(f"{name}_piece")
    return s3d.group(name, s3d.transform(serving_tray_piece, x=-65, y=0, z=-4.5, rx=-90))


def second_cup_body(name):
    second_cup_piece = cup(f"{name}_piece")
    return s3d.group(name, s3d.transform(second_cup_piece, x=-8.66, y=-7.51, z=44, rz=-139.1))


def cup(
    name,
    width=153.03,
    depth=130.1,
    height=88,
    rim_d=120.2,
    base_d=54,
    sphere_d=112.78,
    sphere_z=37.39,
    axis_x=-11.46,
    handle_x=50.54,
    handle_z=1,
    handle_d=48,
    handle_bore=40,
    handle_t=6,
):
    r = rim_d / 2
    z = height / 2
    sr = sphere_d / 2
    end_angle = math.degrees(math.asin((z - sphere_z) / sr))
    outline = s3d.poly(
        [
            (0, -z),
            (base_d / 2, -z),
            s3d.spline(
                [(base_d / 2, -z), (base_d / 2 + 7, -z + 4), (r - 8, -10), (r - 1, 18), (r, z)],
                tangents=((1, 0), (0, 1)),
            ),
            (sr * math.cos(math.radians(end_angle)), z),
            s3d.arc(center=(0, sphere_z), r=sr, start=end_angle, end=-90),
            (0, -z),
        ]
    )
    bowl = s3d.at(s3d.revolve(name, outline), x=axis_x)
    return add_handle(bowl, handle_x, handle_z, handle_d, handle_bore, handle_t)


def add_handle(bowl, x, z, d, bore, t):
    path = s3d.arc(r=(d + bore) / 4, start=-105, end=105)
    handle = s3d.extrude("handle", s3d.stroke(path, (d - bore) / 2), t, both=True)
    handle = s3d.at(handle, rx=90, x=x, z=z)
    return s3d.join(bowl, handle)


def cup_tray(name, w=240, t=15, h=110):
    plate = s3d.extrude(name, s3d.rect(w, h, r=10), t, both=True)
    s3d.pocket(plate, s3d.rect(160, 73), depth=3, on=plate.face("top"))
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, 2, on=s3d.grid(2, 1, 130))
    return plate
