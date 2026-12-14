import sand3d as s3d


def snow_sled():
    part_a = part_a_body()
    steering_assembly = assembly(
        part_a, "steering_assembly", x=289.77, y=-125.58, z=404.75, rx=-82.74, ry=8.76, rz=28.46
    )
    return s3d.assembly("snow_sled", part_a, steering_assembly)


def assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    steering_assembly = s3d.at(steering_assembly_body(name), on=frame)
    s3d.joint(f"{name}_spin", steering_assembly, frame, kind="continuous")
    return steering_assembly


def part_a_body():
    sled_deck = s3d.transform(
        block("sled_deck", 2317.75, 482.6, 19.05), x=-9.68, y=-1.59, z=521.46, rx=7.25, ry=-8.13, rz=26.32
    )
    side_runner_1 = s3d.transform(side_runner("side_runner_1"), x=112.09, y=-221, z=505.76, rx=7.25, ry=-8.13, rz=26.32)
    side_runner_2 = s3d.transform(
        side_runner("side_runner_2"), x=-116.57, y=221.08, z=568.46, rx=7.25, ry=-8.13, rz=26.32
    )
    crossbar = s3d.transform(
        block("crossbar", 482.6, 19.05, 152.4), x=1022.45, y=499.56, z=752.08, rx=8.19, ry=7.18, rz=-62.65
    )
    return s3d.group("part_a_body", sled_deck, side_runner_1, side_runner_2, crossbar)


def steering_assembly_body(name):
    piece = s3d.transform(steering_arm(f"{name}_piece"), x=288.37, y=68.58, z=19.05, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def steering_arm(
    name,
    length=1386.72,
    thickness=38.1,
    height=383.54,
    tab_width=127,
    web_top=68.58,
    tab_top=170.18,
    left_x=-377.35,
    right_x=359.33,
    crest_radius=104.14,
    crest_x=-336.71,
    crest_z=87.63,
    bore=25.4,
):
    bottom = -height / 2
    web_outline = s3d.poly(
        [
            (-length / 2, bottom),
            (length / 2, bottom),
            (length / 2, 0),
            (right_x - tab_width / 2, web_top),
            (-right_x + tab_width / 2, web_top),
            (-length / 2, -38.1),
        ]
    )
    web = s3d.extrude(name, web_outline, thickness / 2)
    web = s3d.at(web, rx=90)
    return add_tabs(web, thickness, tab_width, bottom, tab_top, left_x, right_x, crest_radius, crest_x, crest_z, bore)


def add_tabs(web, t, w, bottom, top, lx, rx, r, cx, cz, bore):
    right = s3d.extrude("square_tab", s3d.rect(w, top - bottom), t / 2)
    right = s3d.at(right, x=rx, y=0, z=(top + bottom) / 2, rx=90)
    right = s3d.transform(right, y=t / 2)
    outline = s3d.poly(
        [
            (lx - w / 2, bottom),
            (lx + w / 2, bottom),
            (lx + w / 2, cz + r),
            (cx, cz + r),
            s3d.arc(center=(cx, cz), r=r, start=90, end=180),
            (lx - w / 2, bottom),
        ]
    )
    left = s3d.extrude("rounded_tab", outline, t / 2)
    left = s3d.hole(left, bore, on=(lx, top - t / 2))
    left = s3d.at(left, rx=90, y=t / 2)
    return s3d.join(web, left, right)


def side_runner(
    name,
    length=2336.8,
    thickness=19.05,
    height=256.63,
    level=20.36,
    end_depth=44.45,
    lower_start=152.4,
    lower_end=914.4,
    upper_start=508.0,
):
    half = length / 2
    low = -height / 2
    end_low = level - end_depth
    profile = s3d.poly(
        [
            (-half, level),
            (upper_start, level),
            (half, height / 2),
            (half, end_low),
            (lower_end, low),
            (lower_start, low),
            (-half, end_low),
        ]
    )
    runner = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(runner, rx=90)
