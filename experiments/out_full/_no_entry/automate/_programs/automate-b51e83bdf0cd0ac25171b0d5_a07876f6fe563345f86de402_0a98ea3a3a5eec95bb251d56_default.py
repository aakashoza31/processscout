import math
import sand3d as s3d


def rail_clamp_fixture():
    fixture_base = fixture_base_body()
    left_clamp_carriage = clamp_carriage(fixture_base, "left_clamp_carriage", x=61.84, y=9.39, z=15, rx=-90)
    right_clamp_carriage = clamp_carriage(
        fixture_base, "right_clamp_carriage", x=-13.14, y=-61.4, z=15, rx=-90, rz=180, range=(-229.5, 108.5)
    )
    return s3d.assembly("rail_clamp_fixture", fixture_base, left_clamp_carriage, right_clamp_carriage)


def clamp_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-177.4, 160.5)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(clamp_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=range)
    return carriage


def fixture_base_body():
    extrusion = s3d.transform(aluminum_extrusion("aluminum_extrusion"), x=-0.02, y=0.04, z=35, rx=90, rz=44.38)
    dowel_1 = s3d.transform(rod("mounting_dowel_1", d=6.35, length=100), x=-41.78, y=75.85, z=50)
    dowel_2 = s3d.transform(rod("mounting_dowel_2", d=6.35, length=100), x=-41.78, y=-5.5, z=50)
    dowel_3 = s3d.transform(rod("mounting_dowel_3", d=6.35, length=100), x=-33.83, y=-5.5, z=50)
    dowel_4 = s3d.transform(rod("mounting_dowel_4", d=6.35, length=100), x=-33.83, y=75.85, z=50)
    base = s3d.transform(mounting_base("mounting_base"), x=8.6, y=5.47, z=23.25)
    return s3d.group("fixture_base", extrusion, dowel_1, dowel_2, dowel_3, dowel_4, base)


def clamp_carriage_body(name):
    dowel = s3d.transform(rod(f"{name}_clamp_dowel", d=6.35, length=65), x=-12.11, y=-32.5, z=0, rx=90)
    bolt = s3d.transform(socket_head_bolt(f"{name}_socket_head_bolt"), x=-12.11, y=-42.75, z=0, rx=90)
    clamp = s3d.transform(rail_clamp(f"{name}_rail_clamp"), x=-12.11, y=-22.63, z=-0.93, rx=90)
    return s3d.group(name, dowel, bolt, clamp)


def aluminum_extrusion(name, w=40, d=20, length=500):
    body = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    cavity = s3d.at(s3d.extrude("core_void", s3d.polygon(8, 14), length + 2, both=True), rz=22.5)
    bores = s3d.at(s3d.cylinder("bore", 4.2, length + 2), z=-(length + 2) / 2)
    bores = s3d.at(bores, on=s3d.grid(2, 1, 20))
    s3d.cut(body, cavity, bores)
    sy = s3d.extrude("slot_y", s3d.rect(9, 3.5), length + 2, both=True)
    sy1 = s3d.at(s3d.copy(sy), y=8.25)
    sy2 = s3d.at(s3d.copy(sy), y=-8.25)
    sx = s3d.extrude("slot_x", s3d.rect(3.5, 9), length + 2, both=True)
    sx1 = s3d.at(s3d.copy(sx), x=18.25)
    sx2 = s3d.at(sx, x=-18.25)
    s3d.cut(body, sy1, sy2, sx1, sx2)
    return body


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def socket_head_bolt(
    name,
    head_d=25,
    head_base=2.25,
    head_top=24.25,
    shank_d=15,
    shank_l=23.62,
    bore_d=6.35,
    flute_d=19.83,
    flute_r=20.91,
    pitch=3,
    cap_d=19.59,
    shoulder_d=19,
):
    bevel = (head_d - shoulder_d) / 2
    head = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, head_base),
                (shoulder_d / 2, head_base),
                (head_d / 2, head_base + bevel),
                (head_d / 2, head_top - (head_d - cap_d) / 2),
                (cap_d / 2, head_top),
                (0, head_top),
            ]
        ),
    )
    head = flute_head(head, flute_d, flute_r, head_top - head_base, head_base)
    core = s3d.at(s3d.cylinder(name + "_core", shank_d - 2, shank_l + 2), z=head_base - shank_l - 2)
    thread = s3d.at(s3d.thread(name + "_thread", shank_d, shank_l, pitch), z=head_base - shank_l - 2)
    head = s3d.join(head, core, thread)
    return axial_bore(head, bore_d, head_top - 2)


def flute_head(ob, diameter, radius, length, base):
    tool = s3d.at(s3d.cylinder("flute", diameter, length), z=base)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(6, radius, start=90)))


def axial_bore(ob, diameter, top):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, top), normal=(0, 0, -1)))


def rail_clamp(
    name,
    w=30,
    d=45,
    h=45,
    axis_y=0.93,
    foot_h=10,
    lip=2,
    waist_d=25.7,
    waist_z=4.37,
    bore_d=15.6,
    pilot_d=6.95,
    top_z=22.37,
    edge_r=1,
):
    low = top_z - h
    shoulder = low + foot_h
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h), y=axis_y, z=low)
    clip = s3d.extrude("clip", s3d.rect(w, d * 2), h * 2, both=True)
    body = s3d.intersect(body, clip)
    body = waist_groove(body, d, waist_d, shoulder + lip, waist_z, top_z - lip, axis_y, h)
    body = dovetail_cut(body, w, d, low, shoulder)
    s3d.fillet(body, edge_r, edges="top")
    s3d.hole(body, pilot_d, on=(0, axis_y))
    s3d.hole(body, bore_d, depth=top_z + waist_z - lip, on=s3d.Frame((0, axis_y, top_z)), csk=(bore_d + edge_r, 90))
    return body


def waist_groove(ob, d, inner_d, bottom, middle, top, y, height):
    groove = s3d.revolve("groove", [(inner_d / 2, middle), (d / 2, bottom), (d, bottom), (d, top), (d / 2, top)])
    groove = s3d.at(groove, y=y)
    half = s3d.at(s3d.extrude("half", s3d.rect(d * 2, d), height * 2, both=True), y=y + d / 2)
    return s3d.cut(ob, s3d.intersect(groove, half))


def dovetail_cut(ob, w, d, low, shoulder):
    outline = s3d.poly([(w * 0.4, low), (w, low), (w, shoulder), (w / 3, shoulder)])
    tool = s3d.at(s3d.extrude("dovetail", outline, d * 2, both=True), rx=90)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(ob, tool, twin)


def mounting_base(
    name,
    w=147.92,
    d=187.94,
    h=46.5,
    plate=25,
    groove_depth=10,
    groove_pitch=50,
    groove_width=20.56,
    undercut=2.5,
    stop_start=67.21,
    stop_front=82.02,
    stop_left=-45.3,
    stop_right=25.45,
    end_left=56.05,
    hole_d=6.35,
    hole_x=-46.4,
    hole_y=29.71,
    hole_dx=7.56,
    hole_dy=81.4,
):
    bottom = -h / 2
    top = bottom + plate
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=5), plate), z=bottom)
    base = dovetails(base, d, top, groove_depth, groove_width, undercut, groove_pitch, -9.25)
    stop_top = h / 2 - 1.5
    stop_profile = s3d.poly(
        [
            (stop_start, top - groove_depth),
            (d / 2, top - groove_depth),
            (d / 2, top),
            (stop_front, stop_top),
            (stop_start, stop_top),
        ]
    )
    stop = s3d.extrude(
        "rear stop",
        stop_profile,
        stop_right - stop_left,
        on=s3d.Frame((stop_left, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    )
    end = s3d.extrude(
        "end stop", stop_profile, w / 2 - end_left, on=s3d.Frame((end_left, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
    s3d.join(base, stop, end)
    s3d.hole(base, hole_d, on=s3d.grid(2, 2, hole_dx, hole_dy, on=s3d.Frame((hole_x, hole_y, stop_top))))
    return base


def dovetails(base, length, top, depth, width, undercut, pitch, center):
    profile = s3d.poly(
        [
            (-width / 2, top + depth),
            (width / 2, top + depth),
            (width / 2, top),
            (width / 2 + undercut, top - depth),
            (-width / 2 - undercut, top - depth),
            (-width / 2, top),
        ]
    )
    cutter = s3d.extrude("dovetail", profile, length + 2, both=True)
    cutter = s3d.at(cutter, rx=90, on=s3d.grid(2, 1, pitch, on=s3d.Frame((center + pitch / 2, 0, 0))))
    return s3d.cut(base, cutter)
