import math
import sand3d as s3d


def safety_grille():
    part_b = part_b_body()
    left_spindle = spinning_spindle(part_b, "left_spindle", x=-0.01, y=-380.96, z=41.37, rx=-89.52, ry=0.6, rz=90)
    right_spindle = spinning_spindle(part_b, "right_spindle", x=-0.05, y=381, z=33.36, rx=-89.52, ry=0.6, rz=90)
    handle_mount = mount(part_b, "handle_mount", x=416.94, y=607.86, z=56.16, ry=-89.52)
    return s3d.assembly("safety_grille", part_b, left_spindle, right_spindle, handle_mount)


def spinning_spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(spindle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spindle, frame, kind="continuous")
    return spindle


def mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pull_handle = s3d.at(handle_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pull_handle, frame, kind="continuous")
    return pull_handle


def part_b_body():
    bracket = s3d.transform(hinge_bracket("hinge_bracket_piece"), x=416.95, y=607.87, z=57.11, rx=-0.6, ry=0.48, rz=0)
    grille = s3d.transform(part_b("part_b_piece"), x=-0.03, y=0.02, z=37.37, rx=-0.6, ry=0.48, rz=0)
    return s3d.group("part_b_body", bracket, grille)


def spindle_body(name):
    piece = s3d.transform(spindle(f"{name}_piece"), rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def handle_mount_body(name):
    piece = s3d.transform(pull_handle(f"{name}_piece"), x=18.98, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def hinge_bracket(
    name,
    w=31.75,
    d=38.52,
    t=1.905,
    crown_d=10.29,
    shoulder_d=9.53,
    shoulder_y=7.85,
    shoulder_z=0.57,
    crown_z=-0.95,
    hole_d=6.35,
    hole_pitch=31.75,
):
    profile = bent_section(d, t, crown_d / 2, shoulder_d / 2, shoulder_y, shoulder_z, crown_z)
    part = s3d.extrude(name, profile, w, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    return mounting_holes(part, hole_d, hole_pitch)


def bent_section(d, t, rc, rs, sy, sz, cz):
    a = math.degrees(math.atan2(sz - cz, sy))
    bottom = sz - rs
    top = bottom + t
    return s3d.poly(
        [
            (-d / 2, bottom),
            (-sy, bottom),
            s3d.arc(center=(-sy, sz), r=rs, start=270, end=360 - a),
            s3d.arc(center=(0, cz), r=rc - t, start=180 - a, end=a),
            s3d.arc(center=(sy, sz), r=rs, start=180 + a, end=270),
            (d / 2, bottom),
            (d / 2, top),
            (sy, top),
            s3d.arc(center=(sy, sz), r=rs - t, start=270, end=180 + a),
            s3d.arc(center=(0, cz), r=rc, start=a, end=180 - a),
            s3d.arc(center=(-sy, sz), r=rs - t, start=360 - a, end=270),
            (-d / 2, top),
        ]
    )


def mounting_holes(part, diameter, pitch):
    return s3d.hole(part, diameter, on=s3d.grid(1, 2, 0, pitch))


def spindle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.4), 1473.2, both=True), ry=90)


def pull_handle(name, arch_d=44.45, t=6.35, bend_d=9.53, bottom_z=-18.98):
    radius = arch_d / 2
    bend = bend_d / 2
    spring = -bend
    corner = bottom_z + bend
    path = s3d.poly(
        [
            (-radius + bend, bottom_z),
            (radius - bend, bottom_z),
            s3d.arc(center=(radius - bend, corner), r=bend, start=270, end=360),
            (radius, spring),
            s3d.arc(center=(0, spring), r=radius, start=0, end=180),
            (-radius, corner),
            s3d.arc(center=(-radius + bend, corner), r=bend, start=180, end=270),
        ]
    )
    handle = s3d.wire(name, path, t, closed=True)
    return s3d.at(handle, rx=90)


def part_b(name, width=1270, depth=1270, thickness=50.8, rail_width=25.4):
    side = thickness
    outer = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    opening = s3d.extrude("opening", s3d.rect(width - 2 * side, depth - 2 * side), thickness + 2, both=True)
    frame = s3d.cut(outer, opening)
    cross = s3d.extrude("crossrail", s3d.rect(width - 2 * side, rail_width), thickness, both=True)
    cross_a = s3d.at(s3d.copy(cross), y=-203.2)
    cross_b = s3d.at(cross, y=203.2)
    s3d.join(frame, cross_a, cross_b)
    return frame
