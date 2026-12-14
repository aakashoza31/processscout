import sand3d as s3d


def pivoting_linkage():
    fixed_pivot = fixed_pivot_body()
    straight_member = member(fixed_pivot, "straight_member", x=-5.04, y=-132.95, z=73.98, rx=-90, ry=13.77, rz=90)
    curved_member = spinning_member(fixed_pivot, "curved_member", x=-17.04, y=-132.95, z=73.98, rx=90, ry=12.67, rz=90)
    return s3d.assembly("pivoting_linkage", fixed_pivot, straight_member, curved_member)


def member(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    straight_member = s3d.at(straight_member_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", straight_member, frame, kind="continuous")
    return straight_member


def spinning_member(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    curved_member = s3d.at(curved_member_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", curved_member, frame, kind="continuous")
    return curved_member


def fixed_pivot_body():
    pivot_pin_piece = s3d.transform(pivot_pin("pivot_pin"), x=-0.04, y=-132.95, z=73.98, rz=90)
    return s3d.group("fixed_pivot", pivot_pin_piece)


def straight_member_body(name):
    straight_member_piece = s3d.transform(straight_link(f"{name}_piece"), x=136.51, z=-5, ry=90, rz=-90)
    return s3d.group(name, straight_member_piece)


def curved_member_body(name):
    curved_member_piece = s3d.transform(curved_link(f"{name}_piece"), x=136.3, z=17, ry=90, rz=-90)
    return s3d.group(name, curved_member_piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.0), 34.0, both=True), rx=90)


def straight_link(name, length=300, width=34, thickness=12):
    end_length = length / 10
    main_length = length - end_length
    end_width = width * 12 / 17
    main_thickness = thickness / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, main_length), main_thickness), y=end_length / 2, z=-6)
    end = s3d.at(s3d.extrude("narrow_end", s3d.rect(end_width, end_length), thickness), y=-main_length / 2, z=-6)
    s3d.join(plate, end)
    groove_width = 2
    groove_depth = main_thickness / 3
    groove_length = main_length / 2
    groove = s3d.at(
        s3d.extrude("groove", s3d.rect(groove_width, groove_length), groove_depth),
        y=0,
        z=-6 + main_thickness - groove_depth,
    )
    grooves = s3d.at(s3d.copy(groove), x=width / 5)
    s3d.cut(plate, groove, grooves)
    s3d.hole(plate, 3, on=s3d.local(plate, 0, -136.51, 0, ry=90), depth=10)
    return plate


def curved_link(name, w=34, length=300, thickness=12, bore_d=3, tab_pitch=24):
    blade_t = thickness / 4
    radius = w / 2
    straight = length - radius
    base = s3d.extrude("blade", s3d.rect(w, straight), blade_t, both=True)
    base = s3d.at(base, y=-radius / 2, z=blade_t / 2)
    cap = s3d.extrude("rounded_tip", s3d.circle(w), blade_t, both=True)
    cap = s3d.at(cap, y=length / 2 - radius, z=blade_t / 2)
    s3d.join(base, cap)
    grooves = s3d.at(s3d.box("groove_tool", 1, length * 0.55, 1), z=blade_t - 0.5)
    grooves = s3d.at(grooves, on=s3d.grid(2, 1, w * 0.29))
    s3d.cut(base, grooves)
    tabs = s3d.extrude("tab", s3d.rect(10, 30), thickness, both=True)
    tabs = s3d.at(tabs, z=thickness / 2)
    tabs = s3d.at(tabs, on=s3d.grid(2, 1, tab_pitch).move(y=-length / 2 + 14))
    s3d.join(base, tabs)
    frames = s3d.grid(2, 1, tab_pitch).move(y=-length / 2 + 14).turn(ry=90)
    s3d.hole(base, bore_d, on=frames, depth=w)
    return s3d.transform(base, z=-thickness / 2, y=0.5)
