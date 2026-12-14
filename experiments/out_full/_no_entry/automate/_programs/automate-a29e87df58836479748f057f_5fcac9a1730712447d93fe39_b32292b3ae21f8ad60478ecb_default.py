import sand3d as s3d
import math


def caster():
    fork = fork_body()
    part_a_body = wheel(fork, "part_a_body", y=-14, z=50, rx=90)
    return s3d.assembly("caster", fork, part_a_body)


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_a_body = s3d.at(
        part_a_body_fn(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_spin", part_a_body, frame, kind="continuous")
    return part_a_body


def fork_body():
    caster_fork_piece = s3d.transform(caster_fork("caster_fork"), z=84.84)
    return s3d.group("fork", caster_fork_piece)


def part_a_body_fn(name):
    part_a_body_piece = s3d.transform(part_a(f"{name}_piece"), x=0, y=0, z=-14, rx=90, ry=0, rz=0)
    return s3d.group(name, part_a_body_piece)


def part_a(name):
    ob = s3d.extrude(name, s3d.circle(100.0), 28.0, both=True)
    s3d.hole(ob, 5.0)
    return s3d.at(ob, rx=90)


def caster_fork(
    name,
    w=105.09,
    d=85.09,
    h=86.41,
    t=2,
    neck_x=4.79,
    neck_y=21,
    bend=7,
    corner=10,
    pitch_x=75,
    pitch_y=60,
    axle=5,
):
    outer = outline(w, d, neck_x, neck_y, bend - t, corner, pitch_x)
    plate = s3d.at(s3d.extrude(name, outer, t), z=h / 2 - t)
    s3d.hole(plate, corner, on=s3d.grid(2, 2, pitch_x, pitch_y).move(z=h / 2))
    s3d.hole(plate, axle, on=s3d.Frame((0, 0, h / 2)))
    wall = s3d.at(s3d.extrude("fold", outer, h - t), z=-h / 2)
    inner = outline(w + t * 2, d - t * 2, neck_x, neck_y, bend, corner - t, pitch_x)
    tool = s3d.at(s3d.extrude("inside", inner, h * 2), z=-h)
    wall = s3d.cut(wall, tool)
    wall = s3d.intersect(wall, fork_envelope(w, d, h, bend))
    plate = s3d.join(plate, wall)
    s3d.hole(plate, axle, on=s3d.Frame((0, -d / 2, -h / 2 + bend), normal=(0, -1, 0)))
    return plate


def outline(w, d, nx, ny, r, c, px):
    q = math.sqrt(0.5)
    cx = px / 2
    cy = d / 2 - c
    upper = [
        (-w / 2, d / 2),
        (-cx, d / 2),
        s3d.arc(center=(-cx, cy), r=c, start=90, end=45),
        (-nx - r * q, ny - r * q),
        s3d.arc(center=(-nx, ny), r=r, start=225, end=270),
        (nx, ny - r),
        s3d.arc(center=(nx, ny), r=r, start=270, end=315),
        (cx - c * q, cy + c * q),
        s3d.arc(center=(cx, cy), r=c, start=135, end=90),
        (w / 2, d / 2),
    ]
    lower = [
        (w / 2, -d / 2),
        (cx, -d / 2),
        s3d.arc(center=(cx, -cy), r=c, start=270, end=225),
        (nx + r * q, -ny + r * q),
        s3d.arc(center=(nx, -ny), r=r, start=45, end=90),
        (-nx, -ny + r),
        s3d.arc(center=(-nx, -ny), r=r, start=90, end=135),
        (-cx + c * q, -cy - c * q),
        s3d.arc(center=(-cx, -cy), r=c, start=315, end=270),
        (-w / 2, -d / 2),
    ]
    return s3d.poly(upper + lower)


def fork_envelope(w, d, h, r):
    q = math.sqrt(0.5)
    profile = s3d.poly(
        [
            (-w / 2, h / 2),
            (w / 2, h / 2),
            (r * q, -h / 2 + r - r * q),
            s3d.arc(center=(0, -h / 2 + r), r=r, start=315, end=225),
        ]
    )
    return s3d.at(s3d.extrude("limit", profile, d * 2, both=True), rx=90)
