import math

import sand3d as s3d


def roller_carriage_alone():
    b0 = roller_carriage_body()
    return s3d.assembly("roller_carriage_alone", b0)


def roller_carriage_body():
    return s3d.group(
        "roller_carriage_body",
        s3d.transform(roller_carriage("roller_carriage"), x=0, y=0, z=93.54, rx=0, ry=0, rz=0),
    )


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
    ob,
    right,
    cap_right,
    depth,
    center,
    shoulder,
    top,
    trim=6,
    tab_length=12.7,
    tab_thickness=5.5,
    tab_z=64.42,
):
    frames = s3d.grid(1, 2, 0, depth - trim, on=s3d.Frame((0, center, 0)))
    cutter = s3d.extrude("cap_end", s3d.rect(cap_right - right, trim), top - shoulder)
    cutter = s3d.at(cutter, on=frames, x=(cap_right + right) / 2, z=shoulder)
    s3d.cut(ob, cutter)
    tab = s3d.extrude("support", s3d.rect(tab_length, trim), tab_thickness, both=True)
    tab = s3d.at(tab, on=frames, x=right + tab_length / 2, z=tab_z)
    s3d.join(ob, tab)


def lower_corner_relief(ob, left, right, depth, center, bottom, clip=5):
    profile = s3d.poly(
        [(depth / 2 - clip, bottom), (depth / 2, bottom), (depth / 2, bottom + clip)]
    )
    tool = s3d.at(
        s3d.extrude("corner", profile, right - left, both=True),
        rx=90,
        rz=90,
        x=(left + right) / 2,
        y=center,
    )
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
        stem,
        ry=90,
        on=s3d.grid(
            1, 2, 0, shaft_pitch, on=s3d.Frame((body_left - stem_length / 2, y_center, shaft_z))
        ),
    )
    head = s3d.extrude("head", s3d.circle(shaft_d), shaft_length, both=True)
    head = s3d.at(
        head,
        ry=90,
        on=s3d.grid(
            1,
            2,
            0,
            shaft_pitch,
            on=s3d.Frame((body_left - stem_length - shaft_length / 2, y_center, shaft_z)),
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
            on=s3d.Frame(
                (roller_x, y_center - (body_depth + roller_length) / 2, -9.04), normal=(0, -1, 0)
            ),
        ),
    )
    lower = s3d.extrude("lower_fastener", s3d.circle(bore_d), shaft_length / 2, both=True)
    lower = s3d.at(
        lower, ry=90, on=s3d.grid(1, 2, 0, shaft_pitch, on=s3d.Frame((body_left, y_center, -67)))
    )
    s3d.join(ob, stem, head, roller, lower)
