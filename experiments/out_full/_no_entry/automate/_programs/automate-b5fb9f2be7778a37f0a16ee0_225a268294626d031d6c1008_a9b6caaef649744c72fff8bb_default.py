import math
import sand3d as s3d


def linear_guide_assembly():
    guide_rail = guide_rail_body()
    sliding_carriage = carriage(guide_rail, "sliding_carriage", x=367.01, y=26.15, z=377.35, ry=90)
    return s3d.assembly("linear_guide_assembly", guide_rail, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-1217.6, 616.3))
    return sliding_carriage


def guide_rail_body():
    linear_guide_rail_piece = linear_guide_rail("linear_guide_rail")
    linear_guide_rail_piece = s3d.transform(linear_guide_rail_piece, x=0, y=93.56, z=188.67, rx=0, ry=0, rz=0)
    return s3d.group("guide_rail", linear_guide_rail_piece)


def sliding_carriage_body(name):
    socket_head_cap_screw_1 = socket_head_cap_screw(f"{name}_socket_head_cap_screw_1")
    socket_head_cap_screw_1 = s3d.transform(socket_head_cap_screw_1, x=54.85, y=-47, z=-12.5, rx=90, ry=0, rz=90)
    carriage_backing_plate_piece = carriage_backing_plate(f"{name}_carriage_backing_plate")
    carriage_backing_plate_piece = s3d.transform(
        carriage_backing_plate_piece, x=150.35, y=-55.63, z=-72.5, rx=90, ry=0, rz=90
    )
    carriage_track_plate_piece = carriage_track_plate(f"{name}_carriage_track_plate")
    carriage_track_plate_piece = s3d.transform(
        carriage_track_plate_piece, x=44.35, y=-119.5, z=-72.5, rx=-90, ry=0, rz=90
    )
    socket_head_cap_screw_2 = socket_head_cap_screw(f"{name}_socket_head_cap_screw_2")
    socket_head_cap_screw_2 = s3d.transform(socket_head_cap_screw_2, x=54.85, y=-47, z=-132.5, rx=90, ry=0, rz=90)
    roller_carriage_piece = roller_carriage(f"{name}_roller_carriage")
    roller_carriage_piece = s3d.transform(roller_carriage_piece, x=87.27, y=-17.7, z=-66.4, rx=-90, ry=0, rz=90)
    return s3d.group(
        name,
        socket_head_cap_screw_1,
        carriage_backing_plate_piece,
        carriage_track_plate_piece,
        socket_head_cap_screw_2,
        roller_carriage_piece,
    )


def socket_head_cap_screw(name, length=48, shaft_d=8, head_d=13, head_l=7.2):
    tip_l = 0.8
    shaft_l = length - head_l - tip_l
    shaft = s3d.at(
        s3d.extrude("shank", s3d.circle(shaft_d), shaft_l, both=True), x=-length / 2 + head_l + shaft_l / 2, ry=90
    )
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_l, both=True), x=-length / 2 + head_l / 2, ry=90)
    tip = s3d.at(s3d.cone("tip", shaft_d, tip_l, d2=shaft_d - 1.6), x=length / 2 - tip_l, ry=90)
    screw = s3d.join(head, shaft, tip)
    socket = s3d.at(s3d.extrude("socket", s3d.polygon(6, 5.8), 4, both=True), x=-length / 2 + 2, ry=90)
    s3d.cut(screw, socket)
    return screw


def linear_guide_rail(
    name,
    length=2000.02,
    depth=152.5,
    height=377.37,
    beam_height=200,
    beam_depth=64,
    cover_length=875,
    cover_height=76,
    support_width=100,
    foot_thickness=15,
    foot_lift=21,
    bore_d=9,
):
    y_back = -depth / 2
    top = height / 2
    profile = s3d.poly(
        [
            (y_back, top - beam_height),
            (y_back + beam_depth, top - beam_height),
            (y_back + beam_depth, top - 8),
            (y_back + 44, top - 8),
            (y_back + 44, top),
            (y_back + 8, top),
            (y_back + 8, top - 8),
            (y_back, top - 15),
            (y_back + 14, top - 22),
            (y_back + 14, top - 29),
            (y_back, top - 29),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90, rz=90)
    covers = s3d.at(
        s3d.extrude("lower_cover", s3d.rect(cover_length, 85), cover_height, both=True),
        on=s3d.grid(2, 1, length / 2).move(y=y_back + 85 / 2, z=top - beam_height - cover_height / 2),
    )
    s3d.join(rail, covers)
    add_supports(rail, length, depth, height, support_width, foot_thickness, foot_lift, bore_d)
    add_plates(rail, length, support_width, top, y_back + beam_depth)
    return rail


def add_plates(rail, length, width, top, back):
    plate_depth = 30
    plate_height = 175
    plate = s3d.extrude("mounting_plate", s3d.rect(width, plate_depth), plate_height, both=True)
    ends = s3d.at(
        plate, on=s3d.grid(2, 1, length - width).move(y=back + plate_depth / 2, z=top - 15 - plate_height / 2)
    )
    center = s3d.at(
        s3d.extrude("center_plate", s3d.rect(width * 2, plate_depth), plate_height, both=True),
        y=back + plate_depth / 2,
        z=top - 15 - plate_height / 2,
    )
    s3d.join(rail, ends, center)


def add_supports(rail, length, depth, height, width, thickness, lift, bore_d):
    top = height / 2
    outline = s3d.poly(
        [
            (-depth / 2, -top + lift + thickness),
            (depth / 2, -top + lift + thickness),
            (depth / 2, top - 50),
            (depth / 2 - 35, top - 15),
            (-5, top - 15),
            (-5, -top + lift + thickness),
        ]
    )
    upright = s3d.at(s3d.extrude("upright", outline, width, both=True), rx=90, rz=90)
    opening_depth = depth - 68
    opening = s3d.at(
        s3d.extrude("opening", s3d.rect(width * 2, opening_depth, r=10), height - 150, both=True),
        y=-depth / 2 + opening_depth / 2,
        z=-top + lift + thickness + (height - 150) / 2,
    )
    s3d.cut(upright, opening)
    channels = s3d.at(
        s3d.extrude("web_relief", s3d.rect(30, 50), height - 100, both=True),
        on=s3d.grid(2, 1, width - 30).move(y=depth / 2 - 35, z=-15),
    )
    s3d.cut(upright, channels)
    foot = s3d.at(s3d.extrude("foot", s3d.rect(width, depth), thickness), z=-top + lift)
    s3d.join(upright, foot)
    fasteners = s3d.at(
        s3d.cylinder("bolt", bore_d, lift + thickness * 2),
        on=s3d.grid(2, 2, width - bore_d * 2, depth - bore_d * 3).move(z=-top),
    )
    s3d.join(upright, fasteners)
    s3d.join(rail, s3d.at(upright, on=s3d.grid(4, 1, length / 4)))


def carriage_backing_plate(name):
    return s3d.extrude(name, s3d.rect(10.0, 110.0), 60.0, both=True)


def carriage_track_plate(
    name, w=153, d=152, h=40, plate_t=16, rim_h=5, rim_w=13, rail_w=20, groove_w=6, groove_h=10, track_w=4
):
    floor = -1
    top = floor + plate_t
    ob = s3d.at(s3d.extrude(name, s3d.rect(w, d), plate_t, both=True), z=(floor + top) / 2)
    rim = s3d.at(s3d.extrude("rim", s3d.rect(w, d), rim_h), z=top)
    opening = s3d.loft(
        "recess",
        s3d.station(top, w - 2 * rim_w, d - 2 * (rim_w + 2), n=40),
        s3d.station(h / 2, w - 2 * rim_w + 4, d - 2 * rim_w, n=40),
        s3d.station(h, w - 2 * rim_w + 4, d - 2 * rim_w, n=40),
    )
    s3d.cut(rim, opening)
    end = s3d.at(s3d.extrude("end_step", s3d.rect(groove_w, d), rim_h), x=w / 2 - groove_w / 2, z=top)
    s3d.cut(rim, end)
    rail = s3d.at(s3d.extrude("rail", s3d.rect(rail_w, d), h / 2 + floor), x=w / 2 - rail_w / 2, z=-h / 2)
    groove = s3d.at(
        s3d.extrude("rail_groove", s3d.rect(groove_w, d), groove_h),
        x=w / 2 - groove_w / 2,
        z=-h / 2 + (h / 2 + floor - groove_h) / 2,
    )
    s3d.cut(rail, groove)
    s3d.join(ob, rim, rail)
    add_track(ob, plate_t, track_w, floor)
    return ob


def add_track(ob, thickness, width, z):
    path = s3d.spline(
        [
            (-4, -45),
            (-36, -38),
            (-46, -30),
            (-36, -22),
            (28, -9),
            (40, 0),
            (28, 9),
            (-36, 22),
            (-46, 30),
            (-36, 38),
            (-4, 45),
        ],
        tangents=((-1, 0), (1, 0)),
    )
    tool = s3d.at(s3d.extrude("track", s3d.stroke(path, width), thickness + 2), z=z - 1)
    s3d.cut(ob, tool)


def roller_carriage(
    name,
    w=97.78,
    d=166.12,
    h=187.08,
    body_left=-32.93,
    body_right=11.7,
    body_depth=152,
    y_center=6.1,
    notch_x=-25.3,
    notch_bottom=22.92,
    notch_top=57.92,
    flange_left=-31.3,
    shoulder_x=17.7,
    shoulder_z=85,
    flange_z=87.27,
):
    edge = 0.46
    bottom = -h / 2 + edge
    outline = s3d.poly(
        [
            (body_left, bottom),
            (body_right, bottom),
            (body_right, shoulder_z),
            (shoulder_x, shoulder_z),
            (shoulder_x, flange_z),
            (w / 2 - edge, flange_z),
            (w / 2 - edge, -bottom),
            (flange_left, -bottom),
            (flange_left, notch_top),
            (notch_x, notch_top),
            (notch_x, notch_bottom),
            (body_left, notch_bottom),
        ]
    )
    ob = s3d.at(s3d.extrude(name, outline, body_depth, both=True), rx=90, y=y_center)
    lower_corner_relief(ob, body_left, body_right, body_depth, y_center, bottom)
    end_supports(ob, body_right, w / 2 - edge, body_depth, y_center, shoulder_z, -bottom)
    add_mounts(ob, body_left, y_center, body_depth, d - body_depth)
    return ob


def end_supports(
    ob, right, cap_right, depth, center, shoulder, top, trim=6, tab_length=12.7, tab_thickness=5.5, tab_z=64.42
):
    frames = s3d.grid(1, 2, 0, depth - trim, on=s3d.Frame((0, center, 0)))
    cutter = s3d.extrude("cap_end", s3d.rect(cap_right - right, trim), top - shoulder)
    cutter = s3d.at(cutter, on=frames, x=(cap_right + right) / 2, z=shoulder)
    s3d.cut(ob, cutter)
    tab = s3d.extrude("support", s3d.rect(tab_length, trim), tab_thickness, both=True)
    tab = s3d.at(tab, on=frames, x=right + tab_length / 2, z=tab_z)
    s3d.join(ob, tab)


def lower_corner_relief(ob, left, right, depth, center, bottom, clip=5):
    profile = s3d.poly([(depth / 2 - clip, bottom), (depth / 2, bottom), (depth / 2, bottom + clip)])
    tool = s3d.at(s3d.extrude("corner", profile, right - left, both=True), rx=90, rz=90, x=(left + right) / 2, y=center)
    twin = s3d.transform(s3d.copy(tool), mirror="y", y=2 * center)
    s3d.cut(ob, tool, twin)


def add_mounts(
    ob,
    body_left,
    y_center,
    body_depth,
    edge_allowance,
    bore_d=6.8,
    bore_pitch=120,
    bore_z=32.42,
    shaft_d=13,
    shaft_length=5.5,
    stem_d=8,
    stem_length=10,
    shaft_pitch=140,
    shaft_z=-7.08,
    roller_d=15.88,
    roller_length=12.7,
    roller_pitch=115.92,
    roller_x=-16.3,
):
    bore_frame = s3d.Frame((-25.3, y_center, bore_z), normal=(-1, 0, 0))
    s3d.hole(ob, bore_d, on=s3d.grid(3, 1, bore_pitch / 2, on=bore_frame), depth=23.25)
    stem = s3d.extrude("axle", s3d.circle(stem_d), stem_length, both=True)
    stem = s3d.at(
        stem, ry=90, on=s3d.grid(1, 2, 0, shaft_pitch, on=s3d.Frame((body_left - stem_length / 2, y_center, shaft_z)))
    )
    head = s3d.extrude("head", s3d.circle(shaft_d), shaft_length, both=True)
    head = s3d.at(
        head,
        ry=90,
        on=s3d.grid(
            1, 2, 0, shaft_pitch, on=s3d.Frame((body_left - stem_length - shaft_length / 2, y_center, shaft_z))
        ),
    )
    roller = s3d.extrude("roller", s3d.circle(roller_d), roller_length, both=True)
    roller = s3d.at(
        roller,
        on=s3d.grid(
            1,
            2,
            0,
            roller_pitch,
            on=s3d.Frame((roller_x, y_center - (body_depth + roller_length) / 2, -9.04), normal=(0, -1, 0)),
        ),
    )
    lower = s3d.extrude("lower_fastener", s3d.circle(bore_d), shaft_length / 2, both=True)
    lower = s3d.at(lower, ry=90, on=s3d.grid(1, 2, 0, shaft_pitch, on=s3d.Frame((body_left, y_center, -67))))
    s3d.join(ob, stem, head, roller, lower)
