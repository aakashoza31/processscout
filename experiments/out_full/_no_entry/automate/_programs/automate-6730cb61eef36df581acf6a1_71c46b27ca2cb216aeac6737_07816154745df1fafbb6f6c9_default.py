import math
import sand3d as s3d


def locking_clamp():
    part_b = part_b_body()
    lever = spinning_lever(part_b, "lever", x=-18.48, y=51.94, z=81.84, rx=90, ry=28.34, rz=90)
    return s3d.assembly("locking_clamp", part_b, lever)


def spinning_lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def part_b_body():
    locking_cam_piece = s3d.transform(locking_cam("part_b_locking_cam"), x=2.3, y=49.9, z=79.8)
    clamp_bracket_piece = s3d.transform(clamp_bracket("part_b_clamp_bracket"), x=2.3, y=42.55, z=94.3)
    return s3d.group("part_b_body", locking_cam_piece, clamp_bracket_piece)


def lever_body(name):
    lever_piece = s3d.transform(operating_lever(f"{name}_piece"), x=-43.62, y=-43.62, z=3, ry=-90, rz=-90)
    return s3d.group(name, lever_piece)


def locking_cam(
    name,
    length=29.57,
    cam_d=11.6,
    thickness=4,
    cam_length=6.17,
    bore_d=2.85,
    pitch=15,
    row_pitch=6,
    relief_d=6.5,
    relief_depth=7.6,
    hole_x=0.14,
    hole_y=-0.11,
):
    radius = cam_d / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(length, cam_d), thickness, both=True), z=radius - thickness / 2)
    cam = s3d.at(
        s3d.extrude("cam", s3d.circle(cam_d), cam_length, both=True),
        ry=90,
        x=-(length - cam_length) / 2,
    )
    body = s3d.join(body, cam)
    drill_plate(body, bore_d, pitch, row_pitch, radius, hole_x, hole_y)
    clear_cam(body, relief_d, relief_depth, hole_x - pitch / 2, hole_y, row_pitch, radius - thickness)
    drill_end(body, bore_d, length, radius)
    return s3d.transform(body, rx=45)


def drill_plate(ob, diameter, pitch, row_pitch, radius, x, y):
    s3d.hole(ob, diameter, on=s3d.grid(2, 2, pitch, row_pitch, on=s3d.Frame((x, y, radius))))


def clear_cam(ob, diameter, depth, x, y, pitch, top):
    s3d.hole(ob, diameter, depth=depth, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top))))


def drill_end(ob, diameter, length, radius):
    s3d.hole(
        ob,
        diameter,
        on=s3d.grid(2, 1, radius, 0, on=s3d.Frame((-length / 2, 0, 0), normal=(-1, 0, 0))),
    )


def clamp_bracket(
    name,
    w=31,
    d=56.27,
    h=29,
    hook_y=19.65,
    hook_z=6,
    outer_d=17,
    bore_d=9.1,
    back_y=-15.65,
    back_bore=22,
    mouth=14,
    draft=1,
    hole_d=2.85,
    pitch_radius=8.08,
):
    r = outer_d / 2
    inner = bore_d / 2
    side = s3d.poly(
        [
            (-d / 2, -h / 2),
            (-1, -h / 2),
            (7, -6.4),
            (5.7, -4),
            s3d.arc(center=(8.82, -1.52), r=4, start=218, end=128),
            (
                hook_y + inner * math.cos(math.radians(128)),
                hook_z + inner * math.sin(math.radians(128)),
            ),
            s3d.arc(center=(hook_y, hook_z), r=inner, start=128, end=-52),
            s3d.arc(center=(18.83, -1.45), r=1, start=128, end=270),
            s3d.arc(center=(hook_y, hook_z), r=r, start=-95.5, end=90),
            (-d / 2, h / 2),
        ]
    )
    solid = s3d.at(s3d.extrude(name, side, w, both=True), rx=90, rz=90)
    plan = s3d.poly(
        [
            (-w / 2, hook_y + r),
            (w / 2, hook_y + r),
            (w / 2, back_y),
            s3d.arc(center=(0, back_y), r=w / 2, start=0, end=-54),
            (mouth / 2, back_y - back_bore / 2),
            (mouth / 2, back_y),
            (-mouth / 2, back_y),
            (-mouth / 2, back_y - back_bore / 2),
            s3d.arc(center=(0, back_y), r=w / 2, start=-126, end=-180),
        ]
    )
    envelope = s3d.extrude("plan", plan, h, both=True)
    s3d.hole(envelope, back_bore, on=(0, back_y))
    solid = s3d.intersect(solid, envelope)
    limit = s3d.loft("draft", s3d.station(-h / 2, w - 2 * draft, d * 2, n=40), s3d.station(h / 2, w, d * 2, n=40))
    solid = s3d.intersect(solid, limit)
    return mounting_holes(solid, hole_d, pitch_radius)


def mounting_holes(ob, diameter, radius, depth=7):
    frame = s3d.Frame((0.14, 0.69, -8), normal=(0, 1, -1)).offset(depth / 2)
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=frame))


def operating_lever(
    name,
    thickness=6,
    span=94.75,
    head_d=11.6,
    head_c=41.58,
    pivot_c=43.62,
    bore_d=3.1,
    slot_outer=14.65,
    slot_inner=8.45,
    slot_sweep=56.6,
):
    radius = head_d / 2
    corner = radius / math.sqrt(2)
    tail = -span / 2
    plane = s3d.Frame((-thickness / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    outline = s3d.poly(
        [
            (tail, tail + 2 * corner),
            (head_c - corner, head_c + corner),
            s3d.arc(center=(head_c, head_c), r=radius, start=135, end=-45),
            (tail + 2 * corner, tail),
        ]
    )
    arm = s3d.extrude(name, outline, thickness * 2 / 3, on=plane.offset(thickness / 3))
    head_frame = s3d.Frame((-thickness / 2, head_c, head_c), normal=(1, 0, 0), up=(0, 0, 1))
    head = s3d.extrude("head", s3d.circle(head_d), thickness, on=head_frame)
    arm = s3d.join(arm, head)
    arm = pivot_hole(arm, bore_d, pivot_c)
    return curved_slot(arm, pivot_c, (slot_outer + slot_inner) / 4, bore_d, slot_sweep, thickness)


def pivot_hole(ob, diameter, center):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, center, center), normal=(1, 0, 0)))


def curved_slot(ob, center, radius, width, sweep, thickness):
    path = s3d.arc(center=(center, center), r=radius, start=225 - sweep / 2, end=225 + sweep / 2)
    frame = s3d.Frame((-thickness / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    tool = s3d.extrude("slot", s3d.stroke(path, width), thickness, on=frame)
    return s3d.cut(ob, tool)
