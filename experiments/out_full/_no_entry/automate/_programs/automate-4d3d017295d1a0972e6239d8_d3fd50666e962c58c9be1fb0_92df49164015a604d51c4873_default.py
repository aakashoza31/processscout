import sand3d as s3d


def dremel_router_table():
    table_support = table_support_body()
    spindle = spinning_spindle(table_support, "spindle", y=41.5, z=26.7, rx=-90)
    return s3d.assembly("dremel_router_table", table_support, spindle, spindle=spindle)


def spinning_spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(spindle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spindle, frame, kind="continuous")
    return spindle


def table_support_body():
    router_tabletop = s3d.transform(router_tabletop_part("router_tabletop"), y=-3.5, z=39.7, rx=180)
    table_leg_panel_1 = s3d.transform(block("table_leg_panel_1", 2.7, 37, 37), x=-48.65, y=53, z=19.2)
    table_leg_panel_2 = s3d.transform(block("table_leg_panel_2", 2.7, 37, 37), x=48.65, y=53, z=19.2)
    table_leg_panel_3 = s3d.transform(block("table_leg_panel_3", 2.7, 37, 37), x=28.8, y=-77.15, z=19.2, rz=90)
    dremel_clamp_piece = s3d.transform(dremel_clamp_part("dremel_clamp"), y=72.5, z=21.2)
    table_leg_panel_4 = s3d.transform(block("table_leg_panel_4", 2.7, 37, 37), x=-48.65, y=-60, z=19.2)
    side_brace_1 = s3d.transform(block("side_brace_1", 2.7, 17.3, 37), x=-38.65, y=70.15, z=19.2, rz=90)
    table_leg_panel_5 = s3d.transform(block("table_leg_panel_5", 2.7, 37, 37), x=-28.8, y=-77.15, z=19.2, rz=90)
    side_brace_2 = s3d.transform(block("side_brace_2", 2.7, 17.3, 37), x=38.65, y=70.15, z=19.2, rz=90)
    table_leg_panel_6 = s3d.transform(block("table_leg_panel_6", 2.7, 37, 37), x=48.65, y=-60, z=19.2)
    return s3d.group(
        "table_support",
        router_tabletop,
        table_leg_panel_1,
        table_leg_panel_2,
        table_leg_panel_3,
        dremel_clamp_piece,
        table_leg_panel_4,
        side_brace_1,
        table_leg_panel_5,
        side_brace_2,
        table_leg_panel_6,
    )


def spindle_body(name):
    spindle_piece = s3d.transform(spindle_wheel(f"{name}_piece"), z=18.5, rx=90)
    return s3d.group(name, spindle_piece)


def router_tabletop_part(name, w=100, d=150, t=4, notch_w=60, notch_depth=5, slot_l=28, slot_w=2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    notch = s3d.extrude("notch", s3d.rect(notch_w, notch_depth), t + 2, both=True)
    notch = s3d.at(notch, y=-d / 2 + notch_depth / 2)
    s3d.cut(plate, notch)
    slot = s3d.extrude("slot", s3d.slot(slot_l, slot_w), t + 2, both=True)
    slot = s3d.at(slot, y=-d / 2 + 29)
    s3d.cut(plate, slot)
    return plate


def spindle_wheel(name, flange_d=38, flange_l=1, stem_d=8, stem_l=16, wheel_d=18, wheel_l=20):
    flange = s3d.transform(s3d.extrude("flange", s3d.circle(flange_d), flange_l, both=True), rx=90)
    flange = s3d.transform(flange, y=-18)
    stem = s3d.transform(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), rx=90)
    stem = s3d.transform(stem, y=-9.5)
    wheel = s3d.transform(s3d.extrude("wheel", s3d.circle(wheel_d), wheel_l, both=True), rx=90)
    wheel = s3d.transform(wheel, y=8.5)
    return s3d.join(flange, stem, wheel)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def dremel_clamp_part(name, w=60, t=12, h=41, bore_d=29, bore_z=5.5):
    body = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    bore_frame = s3d.local(body, z=bore_z, rx=90)
    s3d.hole(body, bore_d, on=bore_frame)
    return body
