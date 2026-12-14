import math
import sand3d as s3d


def industrial_workbench():
    machine_base = machine_base_body()
    sliding_carriage = guide_carriage(machine_base, "sliding_carriage", x=1060.61, y=-432.17, z=1641.92)
    left_access_panel = hinged_panels(
        machine_base, "left_access_panel", x=1239.96, y=-651.75, z=1550, rx=90, ry=-0.67, rz=180
    )
    right_access_panel = hinged_panels(machine_base, "right_access_panel", x=1239.96, y=748.25, z=1550, rx=90, ry=0.8)
    return s3d.assembly("industrial_workbench", machine_base, sliding_carriage, left_access_panel, right_access_panel)


def guide_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(
        sliding_carriage_body(
            f"{name}",
        ),
        on=frame,
    )
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-1600, 48))
    return sliding_carriage


def hinged_panels(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    access_panel = s3d.at(access_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", access_panel, frame, kind="continuous")
    return access_panel


def machine_base_body():
    part_a_piece = s3d.transform(part_a("part_a_piece"), x=-0.04, y=10.75, z=850)
    right_guide_block_piece = s3d.transform(
        right_guide_block("right_guide_block_piece"), x=1010.25, y=-432.17, z=1625.96, rz=90
    )
    support_bracket_piece = s3d.transform(support_bracket("support_bracket_piece"), x=935.23, y=-622.17, z=1642.51)
    curved_handle_piece = s3d.transform(curved_handle("curved_handle_piece"), x=739.55, y=-749.98, z=1375)
    return s3d.group("machine_base", part_a_piece, right_guide_block_piece, support_bracket_piece, curved_handle_piece)


def sliding_carriage_body(name):
    piece = s3d.transform(left_guide_block(f"{name}_piece"), x=75.91, y=0, z=-15.96, rz=90)
    return s3d.group(name, piece)


def access_panel_body(name):
    piece = s3d.transform(access_panel(f"{name}_piece"), x=0, y=-275, z=337.5, rx=90)
    return s3d.group(name, piece)


# PART FUNCTIONS


def part_a(
    name,
    length=4500,
    depth=1575,
    height=1700,
    wall=50,
    setback=75,
    casing_length=3500,
    step_x=675,
    leg_x=1034.98,
):
    left = -length / 2
    right = length / 2
    front = -depth / 2
    back = depth / 2
    end = left + casing_length
    roof = height / 2 - 2 * wall
    plan = s3d.poly(
        [
            (left, front),
            (step_x, front),
            (step_x, front + setback),
            (right, front + setback),
            (right, back),
            (left, back),
        ]
    )
    base = s3d.extrude(name, plan, wall)
    lid_plan = s3d.poly(
        [(left, front), (step_x, front), (step_x, front + setback), (end, front + setback), (end, back), (left, back)]
    )
    lid = s3d.at(s3d.extrude("roof", lid_plan, wall), z=roof - wall)
    rear = panel("closed_end", wall, depth, roof, left + wall / 2, 0, roof / 2)
    far = panel("side", casing_length, wall, roof, left + casing_length / 2, back - wall / 2, roof / 2)
    near = panel(
        "side", step_x - left, wall + setback, roof, (left + step_x) / 2, front + (wall + setback) / 2, roof / 2
    )
    short = panel("side_step", end - step_x, wall, roof, (step_x + end) / 2, front + setback + wall / 2, roof / 2)
    divider = panel("partition", casing_length, wall, roof, left + casing_length / 2, setback / 2, roof / 2)
    base = s3d.join(base, lid, rear, far, near, short, divider)
    stand_front = front + setback
    stand_depth = back - stand_front
    leg_height = height / 2
    center_y = (stand_front + back) / 2
    end_frames = s3d.grid(2, 2, length - wall, stand_depth - wall, on=s3d.Frame((0, center_y, -leg_height)))
    legs = s3d.at(s3d.extrude("legs", s3d.rect(wall, wall), leg_height), on=end_frames)
    middle = s3d.at(
        s3d.extrude("middle_legs", s3d.rect(wall, wall), leg_height),
        on=s3d.grid(1, 2, 0, stand_depth - wall, on=s3d.Frame((leg_x, center_y, -leg_height))),
    )
    rail_z = -leg_height + 4 * wall + wall / 2
    long = s3d.at(
        s3d.extrude("lower_long", s3d.rect(length, wall), wall, both=True),
        on=s3d.grid(1, 2, 0, stand_depth - wall, on=s3d.Frame((0, center_y, rail_z))),
    )
    cross = s3d.at(
        s3d.extrude("lower_cross", s3d.rect(wall, stand_depth), wall, both=True),
        on=s3d.grid(2, 1, length - wall, 0, on=s3d.Frame((0, center_y, rail_z))),
    )
    mid_cross = panel("middle_cross", wall, stand_depth, wall, leg_x, center_y, rail_z)
    rim = s3d.at(
        s3d.extrude("tray_rim", s3d.rect(right - end, wall / 2), wall),
        on=s3d.grid(1, 2, 0, stand_depth - wall / 2, on=s3d.Frame(((end + right) / 2, center_y, wall))),
    )
    tip = panel("tray_end", wall / 2, stand_depth, wall, right - wall / 4, center_y, wall * 1.5)
    handle = tray_handle(end, right, setback / 2, wall)
    fitting = s3d.at(
        s3d.extrude("roof_fitting", s3d.circle(2 * wall), 2 * wall, both=True),
        x=end - 2 * wall,
        y=stand_front + 2 * wall,
        z=roof + wall,
        rx=90,
    )
    return s3d.join(base, legs, middle, long, cross, mid_cross, rim, tip, handle, fitting)


def panel(name, w, d, h, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)


def tray_handle(start, end, y, t):
    span = (end - start) / 2 + t
    x = end - span / 2
    posts = s3d.at(
        s3d.extrude("handle_posts", s3d.rect(t / 2, t / 2), 4 * t),
        on=s3d.grid(2, 1, span - t / 2, 0, on=s3d.Frame((x, y, t))),
    )
    bar = panel("handle_bar", span, t / 2, t / 2, x, y, 5 * t - t / 4)
    return s3d.join(bar, posts)


def right_guide_block(name, w=175, d=130, h=50, t=10, rail=30, radius=5, notch=60):
    z0 = -25.96
    rear = 62.75
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), y=rear - d / 2, z=z0)
    base = front_relief(base, notch, rear - d, 17.39, t, z0)
    outer = guide_outer(w - 15, rear, z0 + t, h - t, radius)
    inner = guide_cavity(w - 2 * (rail + 7.5), rear - 17, z0 + t, h - t, rail / 2)
    s3d.cut(outer, inner)
    trim = s3d.poly([(-70, 39.71), (-40, 9.71), (40, 9.71), (70, 39.71), (70, 60), (-70, 60)])
    cutter = s3d.at(s3d.extrude("rear_height", trim, d * 2, both=True), rx=90)
    s3d.cut(outer, cutter)
    s3d.join(base, outer)
    return base


def front_relief(ob, width, front, depth, t, z):
    profile = s3d.poly(
        [(-width / 2, front + depth), (width / 2, front + depth), (width / 2 - t, front), (-width / 2 + t, front)]
    )
    tool = s3d.at(s3d.extrude("front_relief", profile, t * 2), z=z - t / 2)
    return s3d.cut(ob, tool)


def guide_outer(width, rear, z, height, r):
    front = -22.75
    profile = s3d.poly(
        [(front, z), (rear, z), (rear, z + height), (front + 20, z + height), (front + 20, z + height - 10)]
    )
    ob = s3d.extrude("guide", profile, width, both=True)
    ob = s3d.at(ob, rx=90, rz=90)
    return s3d.fillet(ob, r)


def guide_cavity(width, back, z, height, flare):
    cross = s3d.poly(
        [
            (-width / 2, z - 1),
            (width / 2, z - 1),
            (width / 2, z),
            (width / 2 + 7, z + 20),
            (width / 2 + flare + 5, z + height + 5),
            (-width / 2 - flare - 5, z + height + 5),
            (-width / 2 - 7, z + 20),
            (-width / 2, z),
        ]
    )
    a = s3d.at(s3d.extrude("opening", cross, 200, both=True), rx=90)
    side = s3d.poly([(-100, z - 1), (back, z - 1), (back, z + 8), (back + 20, z + height + 5), (-100, z + height + 5)])
    b = s3d.at(s3d.extrude("back_slope", side, 200, both=True), rx=90, rz=90)
    return s3d.intersect(a, b)


def left_guide_block(
    name,
    w=175.05,
    d=151.88,
    h=51.98,
    t=10,
    saddle_w=130,
    rear=-71.41,
    front=-10.84,
    shoulder=-30.84,
    trough_y=-46.41,
    trough_span=30,
    trough_d=20,
    flare_d=35,
    flare_h=20,
    round_r=5,
    tab_w=60,
    tab_neck=40,
    tab_depth=17.32,
):
    bottom = -h / 2
    top = bottom + h - 2
    base = s3d.at(
        s3d.extrude(
            name,
            s3d.poly(
                [
                    (-w / 2, rear),
                    (w / 2, rear),
                    (w / 2, d / 2 - tab_depth),
                    (tab_neck / 2, d / 2 - tab_depth),
                    (tab_w / 2, d / 2),
                    (-tab_w / 2, d / 2),
                    (-tab_neck / 2, d / 2 - tab_depth),
                    (-w / 2, d / 2 - tab_depth),
                ]
            ),
            t,
        ),
        z=bottom,
    )
    support = saddle(saddle_w, rear, front, shoulder, bottom + t, top, round_r)
    s3d.join(base, support)
    return trough(base, trough_y, trough_span, trough_d, flare_d, flare_h, bottom + t, round_r, top)


def saddle(w, rear, front, shoulder, low, high, r):
    profile = s3d.poly([(rear, low), (front, low), (shoulder, high - 3 * r), (shoulder, high), (rear, high)])
    ob = s3d.at(s3d.extrude("saddle", profile, w, both=True), rx=90, rz=90)
    return s3d.fillet(ob, r, edges="all")


def open_trough(span, d, reach):
    r = d / 2
    return s3d.poly(
        [
            (-span / 2 - r, reach),
            (-span / 2 - r, 0),
            s3d.arc(center=(-span / 2, 0), r=r, start=180, end=270),
            (span / 2, -r),
            s3d.arc(center=(span / 2, 0), r=r, start=270, end=360),
            (span / 2 + r, reach),
        ]
    )


def trough(ob, y, span, d, flare_d, flare_h, z, r, top):
    tool = s3d.at(s3d.extrude("lower_trough", open_trough(span, d, -y), flare_h + r, taper=-20.56), y=y, z=z)
    upper = s3d.at(
        s3d.extrude("upper_trough", open_trough(span, flare_d, -y), top - z, taper=-45), y=y, z=z + r + flare_h
    )
    return s3d.cut(ob, tool, upper)


def access_panel(name):
    return s3d.extrude(name, s3d.rect(30.0, 675.0), 550.0, both=True)


def support_bracket(
    name,
    w=180,
    d=120,
    h=85.02,
    base_t=10,
    rim=10,
    ledge_h=20,
    front_step=20.8,
    recess_floor=1.39,
    recess_w=100,
    recess_top_w=120,
    radius=3,
):
    low = -h / 2
    deck = low + base_t
    top = h / 2
    front = -d / 2 + rim
    back = d / 2 - rim
    step = front + front_step
    slope_start = step + rim
    slope_end = slope_start + (h - base_t - ledge_h) / math.tan(math.radians(60))
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=radius), base_t), z=low)
    profile = s3d.poly(
        [
            (front, deck),
            (front, deck + ledge_h),
            (slope_start, deck + ledge_h),
            (slope_end, top),
            (back, top),
            (back, deck),
        ]
    )
    wall = s3d.extrude("sloping body", profile, w - 2 * rim, both=True)
    wall = s3d.at(wall, rx=90, rz=90)
    base = s3d.join(base, wall)
    return central_relief(base, step, deck + recess_floor, top, recess_w, recess_top_w, rim)


def central_relief(ob, front, floor, top, width, top_width, rim):
    ramp_start = front + rim + 8.27
    ramp_end = ramp_start + (top - floor) / math.tan(math.radians(60))
    tool = s3d.loft(
        "relief",
        s3d.station(floor, width, ramp_start - front, y=(ramp_start + front) / 2, n=100),
        s3d.station(
            top + rim,
            top_width,
            ramp_end - front + rim / math.tan(math.radians(60)),
            y=(ramp_end + front + rim / math.tan(math.radians(60))) / 2,
            n=100,
        ),
    )
    return s3d.cut(ob, tool)


def curved_handle(name, w=75, t=10, h=100, reach=96.06, bar=24, corner=5):
    back = reach / 2
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner), t, both=True)
    plate = s3d.fillet(plate, corner * 0.9, edges="top")
    plate = s3d.at(plate, rx=90, y=back - t / 2)
    arm = curved_arm(name + "_arm", back - t, -back, h, bar, corner)
    return s3d.join(plate, arm)


def curved_arm(name, root, tip, h, width, radius):
    profile = s3d.poly(
        [
            (root, -h / 5),
            s3d.spline(
                [
                    (root, -h / 5),
                    (root - radius, -h / 8),
                    (0, -h / 10),
                    (tip / 2, -h / 25),
                    (tip + radius, h / 6),
                    (tip, h * 0.36),
                ]
            ),
            s3d.spline(
                [
                    (tip, h * 0.36),
                    (tip + radius, h * 0.4),
                    (tip + 2 * radius, h * 0.36),
                    (tip / 2, h * 0.17),
                    (0, h / 10),
                    (root - radius, h / 8),
                    (root, h / 5),
                ]
            ),
            (root, -h / 5),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, width * 2, both=True), rx=90, rz=90)
    half = width / 2
    plan = s3d.poly(
        [
            (-half + radius / 2, tip),
            s3d.spline(
                [
                    (-half + radius / 2, tip),
                    (-half, 0),
                    (-half - radius / 2, root - 2 * radius),
                    (-half - 2 * radius, root),
                ]
            ),
            (half + 2 * radius, root),
            s3d.spline(
                [(half + 2 * radius, root), (half + radius / 2, root - 2 * radius), (half, 0), (half - radius / 2, tip)]
            ),
            (-half + radius / 2, tip),
        ]
    )
    tool = s3d.extrude(name + "_plan", plan, h, both=True)
    arm = s3d.intersect(arm, tool)
    return s3d.fillet(arm, radius, edges="all")
