import math
import sand3d as s3d


def sensor_mount():
    fixed_mount = fixed_mount_body()
    swinging_mount = mount(fixed_mount, "swinging_mount", x=-0.13, y=0.15, z=-0.05)
    return s3d.assembly("sensor_mount", fixed_mount, swinging_mount)


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_mount = s3d.at(swinging_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_mount, frame, kind="continuous")
    return swinging_mount


def fixed_mount_body():
    sensor_bracket_1 = s3d.transform(sensor_bracket("sensor_bracket_1"), x=-6.58, y=0.15, z=9.48, rx=0, ry=0, rz=0)
    return s3d.group("fixed_mount", sensor_bracket_1)


def swinging_mount_body(name):
    piece = s3d.transform(sensor_bracket(f"{name}_piece"), x=6.45, y=-0.14, z=9.52, rx=0, ry=0, rz=178.78)
    return s3d.group(name, piece)


def sensor_bracket(
    name,
    height=19.05,
    outer_d=127,
    wall=3.175,
    foot_t=6.35,
    root_r=5.08,
    nose_d=15.88,
    bore_d=9.53,
    axis_x=50.9,
    nose_x=6.45,
    side_angle=20,
):
    outer_r = outer_d / 2
    inner_r = outer_r - wall
    floor = -height / 2 + foot_t
    profile = s3d.poly(
        [
            (0, -height / 2),
            (outer_r, -height / 2),
            (outer_r, height / 2),
            (inner_r, height / 2),
            (inner_r, floor + root_r),
            s3d.arc(center=(inner_r - root_r, floor + root_r), r=root_r, start=0, end=-90),
            (0, floor),
        ]
    )
    bracket = s3d.at(s3d.revolve(name, profile), x=axis_x)
    bracket = trim_foot(bracket, height, outer_r, nose_x, nose_d, side_angle)
    s3d.hole(bracket, bore_d, on=(nose_x, 0))
    return bracket


def trim_foot(ob, height, radius, nose_x, nose_d, angle):
    reach = radius
    tangent_y = nose_d / 2 / math.cos(math.radians(angle))
    far_y = tangent_y + (reach + nose_x) * math.tan(math.radians(angle))
    outline = s3d.poly(
        [
            (-reach, -far_y),
            s3d.arc(center=(nose_x, 0), r=nose_d / 2, start=-90 + angle, end=90 - angle),
            (-reach, far_y),
        ]
    )
    tool = s3d.extrude("foot_outline", outline, height, both=True)
    return s3d.intersect(ob, tool)
