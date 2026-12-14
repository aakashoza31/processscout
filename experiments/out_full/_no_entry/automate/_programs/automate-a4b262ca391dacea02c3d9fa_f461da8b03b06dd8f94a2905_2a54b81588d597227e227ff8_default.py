import sand3d as s3d


def slotted_mechanism():
    main_housing = main_housing_body()
    rotating_plate = rotor(main_housing, "rotating_plate", x=82.21, y=-46.99, z=36, ry=-90)
    return s3d.assembly("slotted_mechanism", main_housing, rotating_plate)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_plate = s3d.at(rotating_plate_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_plate, frame, kind="continuous")
    return rotating_plate


def main_housing_body():
    mounting_spacer_1 = s3d.transform(block("mounting_spacer_1_piece", 20, 40, 3), x=-43.04, y=0.01, z=46, rx=90, rz=90)
    end_plate_1 = s3d.transform(block("end_plate_1_piece", 100, 60, 6), x=168.21, y=3.01, z=36, rx=90, rz=90)
    curved_aperture_plate_piece = s3d.transform(
        curved_aperture_plate("curved_aperture_plate_piece"), x=-0.04, y=-57.49, z=36.02, rx=90
    )
    slotted_cover_plate_piece = s3d.transform(slotted_cover_plate("slotted_cover_plate_piece"), x=-0.04, y=3.01, z=69)
    mounting_spacer_2 = s3d.transform(block("mounting_spacer_2_piece", 20, 40, 3), x=42.96, y=0.01, z=46, rx=90, rz=90)
    large_bore_plate_piece = s3d.transform(large_bore_plate("large_bore_plate_piece"), x=-0.04, y=-54.49, z=36, rx=90)
    oblong_slot_plate_piece = s3d.transform(oblong_slot_plate("oblong_slot_plate_piece"), x=-0.04, y=56.01, z=36, rx=90)
    end_rail_1 = s3d.transform(block("end_rail_1_piece", 6, 72, 6), x=-168.29, y=-49.99, z=36, rx=90)
    long_rail_1 = s3d.transform(block("long_rail_1_piece", 330.5, 6, 6), x=-0.04, y=-49.99, z=69)
    side_panel_1 = s3d.transform(block("side_panel_1_piece", 89, 40, 3), x=-0.04, y=11.51, z=46, rx=90)
    center_panel_piece = s3d.transform(block("center_panel_piece", 89, 26, 3), x=-0.04, y=0.01, z=24.5)
    long_rail_2 = s3d.transform(block("long_rail_2_piece", 330.5, 6, 6), x=-0.04, y=-49.99, z=3)
    end_plate_2 = s3d.transform(block("end_plate_2_piece", 100, 60, 6), x=-168.29, y=3.01, z=36, rx=90, rz=90)
    end_rail_2 = s3d.transform(block("end_rail_2_piece", 6, 72, 6), x=168.21, y=-49.99, z=36, rx=90)
    four_bore_plate_piece = s3d.transform(four_bore_plate("four_bore_plate_piece"), x=-0.04, y=-45.49, z=36, rx=90)
    notched_rotor_plate_2 = s3d.transform(
        notched_rotor_plate("notched_rotor_plate_2_piece"), x=-79.29, y=3.01, z=36, rx=90, rz=-90
    )
    mounting_tab_piece = s3d.transform(block("mounting_tab_piece", 31, 20, 3), x=-117.52, y=12.17, z=70.5)
    side_panel_2 = s3d.transform(block("side_panel_2_piece", 89, 40, 3), x=-0.04, y=-11.49, z=46, rx=90)
    base_plate_piece = s3d.transform(block("base_plate_piece", 342.5, 100, 6), x=-0.04, y=3.01, z=3)
    return s3d.group(
        "main_housing",
        mounting_spacer_1,
        end_plate_1,
        curved_aperture_plate_piece,
        slotted_cover_plate_piece,
        mounting_spacer_2,
        large_bore_plate_piece,
        oblong_slot_plate_piece,
        end_rail_1,
        long_rail_1,
        side_panel_1,
        center_panel_piece,
        long_rail_2,
        end_plate_2,
        end_rail_2,
        four_bore_plate_piece,
        notched_rotor_plate_2,
        mounting_tab_piece,
        side_panel_2,
        base_plate_piece,
    )


def rotating_plate_body(name):
    rotating_plate_piece = s3d.transform(notched_rotor_plate(f"{name}_piece"), x=0, y=50, z=3, rz=-90)
    return s3d.group(name, rotating_plate_piece)


def curved_aperture_plate(name, w=342.5, d=72, t=3):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 51, on=s3d.grid(4, 1, 80))
    s3d.hole(plate, 10, on=s3d.grid(1, 3, 0, 17))
    bars = s3d.at(s3d.extrude("bridge", s3d.rect(51, 7), t, both=True), on=s3d.grid(4, 1, 80))
    hubs = s3d.at(s3d.cylinder("hub", 14, t), on=s3d.grid(4, 1, 80), z=-t / 2)
    s3d.join(plate, bars, hubs)
    return plate


def notched_rotor_plate(name, w=100, d=60, t=6):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    notch = s3d.at(s3d.extrude("notch", s3d.rect(3, 3), t + 2, both=True), x=w / 2 - 1.5, y=-d / 2 + 3 / 2)
    s3d.cut(plate, notch)
    return plate


def slotted_cover_plate(name, length=342.5, width=100, thickness=6, small_w=32, slot_h=20, large_w=84):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    cut_slots(plate, length, width, thickness, small_w, slot_h, large_w)
    return plate


def cut_slots(plate, length, width, thickness, small_w, slot_h, large_w):
    small_tool = s3d.extrude("small_slot", s3d.rect(small_w, slot_h), thickness + 2, both=True)
    large_tool = s3d.extrude("large_slot", s3d.rect(large_w, slot_h), thickness + 2, both=True)
    small_tool = s3d.at(small_tool, x=-length * 0.34, y=width * 0.25)
    large_tool = s3d.at(large_tool, x=0, y=-width * 0.21)
    s3d.cut(plate, small_tool, large_tool)


def large_bore_plate(name, w=342.5, d=72, t=3, bore_d=51, pitch=81.25, small_d=10):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(4, 1, pitch))
    s3d.hole(plate, small_d, on=s3d.grid(1, 3, 0, 17))
    return plate


def oblong_slot_plate(name, length=342.5, width=72, thickness=6, bore_d=35, bore_spacing=45):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    slot = s3d.extrude("oblong_opening", s3d.slot(bore_spacing + bore_d, bore_d), thickness + 2, both=True)
    square = s3d.extrude("square_opening", s3d.rect(10, 10), thickness + 2, both=True)
    slit = s3d.extrude("slit_opening", s3d.rect(20, 4), thickness + 2, both=True)
    s3d.cut(plate, slot, s3d.at(square, x=-110, y=5), s3d.at(slit, x=-110, y=-17))
    return plate


def four_bore_plate(name, w=330.5, d=60, t=3, bore_d=53, pitch=81.83, small_d=7.5, slot_w=2, slot_l=18):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(4, 1, pitch, 0))
    s3d.hole(plate, small_d, on=s3d.grid(1, 3, 0, 17))
    slots = s3d.at(s3d.extrude("slot", s3d.rect(slot_w, slot_l), t, both=True), on=s3d.grid(2, 1, 2 * pitch, 0))
    return s3d.cut(plate, slots)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
