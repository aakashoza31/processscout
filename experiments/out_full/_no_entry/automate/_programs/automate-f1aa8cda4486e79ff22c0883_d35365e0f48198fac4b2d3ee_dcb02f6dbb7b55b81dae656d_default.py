import math
import sand3d as s3d


def hand_lever_mechanism():
    part_b = part_b_body()
    lever = crank_arm(part_b, "lever", x=27, y=0.04, z=16.04, rx=-90, ry=33.22)
    return s3d.assembly("hand_lever_mechanism", part_b, lever)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lever = s3d.at(lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", lever, frame, kind="continuous")
    return lever


def part_b_body():
    frame_tie_bar_piece = s3d.transform(frame_tie_bar("part_b_frame_tie_bar"), x=62.49, y=0.04, z=91.43, ry=90)
    right_support_bracket_piece = s3d.transform(
        right_support_bracket("part_b_right_support_bracket"), x=1.27, y=52.54, z=56.5, rx=-90
    )
    pivot_bearing_block_1 = s3d.transform(
        pivot_bearing_block("part_b_pivot_bearing_block_1"), x=-66.23, y=52.54, z=24.54
    )
    pivot_shaft_piece = s3d.transform(pivot_shaft("part_b_pivot_shaft"), x=27, y=0.04, z=16.04)
    left_support_bracket_piece = s3d.transform(
        left_support_bracket("part_b_left_support_bracket"), x=1.45, y=-52.46, z=56.5, rx=-90
    )
    pivot_bearing_block_2 = s3d.transform(
        pivot_bearing_block("part_b_pivot_bearing_block_2"), x=-66.05, y=-52.46, z=24.54
    )
    return s3d.group(
        "part_b_body",
        frame_tie_bar_piece,
        right_support_bracket_piece,
        pivot_bearing_block_1,
        pivot_shaft_piece,
        left_support_bracket_piece,
        pivot_bearing_block_2,
    )


def lever_body(name):
    lever_piece = s3d.transform(operating_lever(f"{name}_piece"), x=-54.21, y=2.5, z=0, rx=180)
    return s3d.group(name, lever_piece)


def frame_tie_bar(name):
    return s3d.extrude(name, s3d.rect(7.5, 100.0), 2.2, both=True)


def right_support_bracket(
    name,
    w=155,
    d=108.92,
    t=15,
    rail=5,
    corner=5.5,
    tab=15,
    bore=7.5,
    lug_x=25.55,
    lug_y=40.46,
    web_x=57.48,
    web_y=-12.36,
    web_end=51.96,
    web_bottom=-19.93,
    lean=10,
):
    cx = w / 2 - corner
    cy = d / 2 - corner
    ex = cx + corner * math.cos(math.radians(lean))
    ey = cy - corner * math.sin(math.radians(lean))
    bx = ex - (ey + d / 2) * math.tan(math.radians(lean))
    ix = bx - rail * math.cos(math.radians(lean))
    iy = -d / 2 + rail * math.sin(math.radians(lean))
    inner_top = ix + (d / 2 - rail - iy) * math.tan(math.radians(lean))
    outline = s3d.poly(
        [
            (-w / 2, d / 2),
            (cx, d / 2),
            s3d.arc(center=(cx, cy), r=corner, start=90, end=-lean),
            (bx, -d / 2),
            (ix, iy),
            (inner_top, d / 2 - rail),
            (-w / 2 + tab, d / 2 - rail),
            (-w / 2 + tab, d / 2 - rail - bore),
            (-w / 2, d / 2 - rail - bore),
        ]
    )
    body = s3d.extrude(name, outline, t, both=True)
    lug = s3d.at(s3d.extrude("lug", s3d.rect(tab, tab), t, both=True), x=lug_x, y=d / 2 - rail - tab / 2)
    body = s3d.join(body, lug)
    low_right = web_end + tab - rail
    high_y = web_bottom + tab
    web = s3d.extrude(
        "diagonal",
        s3d.poly(
            [
                (web_end + web_bottom - (d / 2 - rail), d / 2 - rail),
                (low_right + high_y - (d / 2 - rail), d / 2 - rail),
                (low_right, high_y),
                (low_right + rail, high_y),
                (low_right, web_bottom),
                (web_end, web_bottom),
            ]
        ),
        t / 2,
        both=True,
    )
    body = s3d.join(body, web)
    return drill_features(body, bore, lug_x, lug_y, web_x, web_y, w, d, rail, tab)


def drill_features(body, bore, lug_x, lug_y, web_x, web_y, w, d, rail, tab):
    s3d.hole(body, bore, on=(lug_x, lug_y))
    s3d.hole(body, bore, on=(web_x, web_y))
    underside = s3d.bbox(body, "-Z").move(x=-w / 2 + tab / 2, y=-(d / 2 - tab / 2))
    s3d.hole(body, rail, on=underside, depth=rail)
    return body


def pivot_bearing_block(name, w=20, d=15, h=20, bore_d=6):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    drill_bore(block, bore_d)
    return block


def drill_bore(block, bore_d):
    s3d.hole(block, bore_d, on=s3d.local(block, rx=90))


def pivot_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(7.45), 120.0, both=True), rx=90)


def left_support_bracket(
    name,
    w=155,
    d=108.92,
    t=15,
    rim=5,
    tab_width=15,
    corner_r=5.5,
    upper_x=25.55,
    upper_y=40.46,
    lower_x=57.48,
    lower_y=-12.36,
):
    top = d / 2
    right = w / 2
    cx = right - corner_r
    cy = top - corner_r
    outline = s3d.poly(
        [
            (-right, top),
            (cx, top),
            s3d.arc(center=(cx, cy), r=corner_r, start=90, end=-10),
            (60.12, -top),
            (55.2, -top + rim / 5),
            (72.5, top - rim),
            (-right + tab_width, top - rim),
            (-right + tab_width, top - tab_width + rim / 2),
            (-right, top - tab_width + rim / 2),
        ]
    )
    part = s3d.extrude(name, outline, t, both=True)
    part = add_web(part, top - rim, t / 2, lower_x, lower_y)
    boss = s3d.at(
        s3d.extrude("upper_boss", s3d.rect(tab_width, tab_width), t, both=True), x=upper_x, y=upper_y + rim / 2
    )
    part = s3d.join(part, boss)
    return drill_support(part, rim, t, -right + tab_width / 2, top - tab_width / 2, upper_x, upper_y, lower_x, lower_y)


def add_web(part, top, thickness, lower_x, lower_y):
    web = s3d.extrude(
        "web",
        s3d.poly(
            [
                (-17, top),
                (7.5, top),
                (61.96, -4.86),
                (65, lower_y - thickness),
                (lower_x - thickness, lower_y - thickness),
            ]
        ),
        thickness,
        both=True,
    )
    return s3d.join(part, web)


def drill_support(part, rim, thickness, left_x, left_y, upper_x, upper_y, lower_x, lower_y):
    s3d.hole(part, rim, on=(left_x, left_y), depth=rim)
    s3d.hole(part, thickness / 2, on=(upper_x, upper_y))
    s3d.hole(part, thickness / 2, on=(lower_x, lower_y))
    return part


def operating_lever(
    name,
    length=128.64,
    width=20,
    height=30,
    bar_thickness=12.5,
    bore_d=20,
    bore_depth=7.5,
    end_hole=7.7,
    end_inset=10.11,
    tab_start=-24.94,
    tab_width=10,
    tab_thickness=5.48,
):
    boss_x = -length / 2 + height / 2
    front = width / 2
    back = -width / 4
    bar = s3d.at(
        s3d.extrude(name, s3d.rect(length - height / 2, front - back), bar_thickness, both=True),
        x=height / 4,
        y=(front + back) / 2,
    )
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(height), front - back, both=True), x=boss_x, y=(front + back) / 2, rx=90
    )
    bar = s3d.join(bar, boss)
    bar = boss_recess(bar, boss_x, front, bore_d, bore_depth)
    bar = s3d.hole(bar, end_hole, on=s3d.Frame((length / 2 - end_inset, (front + back) / 2, bar_thickness / 2)))
    bar = latch_tab(bar, tab_start, tab_width, tab_thickness, back, width / 4)
    return bar


def boss_recess(ob, x, front, diameter, depth):
    return s3d.hole(
        ob, diameter, depth=depth, csk=(diameter + depth * 0.8, 90), on=s3d.Frame((x, front, 0), normal=(0, 1, 0))
    )


def latch_tab(ob, start, width, thickness, back, projection):
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(width, projection), thickness, both=True),
        x=start + width / 2,
        y=back - projection / 2,
    )
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(width / 4, projection / 2), thickness * 2, both=True),
        x=start + width / 4 + width / 8,
        y=back - projection + projection / 4,
    )
    return s3d.join(ob, s3d.cut(tab, notch))
