import sand3d as s3d


def nine_pin_mechanism():
    plate_and_fixed_latch = plate_and_fixed_latch_body()
    west_latch_carriage = latch_carriage(plate_and_fixed_latch, "west_latch_carriage", x=-45.72, z=142.72)
    southwest_latch_carriage = latch_carriage(
        plate_and_fixed_latch, "southwest_latch_carriage", x=-45.72, y=-45.72, z=142.72
    )
    northeast_latch_carriage = latch_carriage(
        plate_and_fixed_latch, "northeast_latch_carriage", x=45.72, y=45.72, z=142.72
    )
    southeast_latch_carriage = latch_carriage(
        plate_and_fixed_latch, "southeast_latch_carriage", x=45.72, y=-45.72, z=142.72
    )
    north_latch_carriage = latch_carriage(plate_and_fixed_latch, "north_latch_carriage", y=45.72, z=142.72)
    east_latch_carriage = latch_carriage(plate_and_fixed_latch, "east_latch_carriage", x=45.72, z=142.72)
    northwest_latch_carriage = latch_carriage(
        plate_and_fixed_latch, "northwest_latch_carriage", x=-45.72, y=45.72, z=142.72
    )
    south_latch_carriage = latch_carriage(plate_and_fixed_latch, "south_latch_carriage", y=-45.72, z=142.72)
    return s3d.assembly(
        "nine_pin_mechanism",
        plate_and_fixed_latch,
        west_latch_carriage,
        southwest_latch_carriage,
        northeast_latch_carriage,
        southeast_latch_carriage,
        north_latch_carriage,
        east_latch_carriage,
        northwest_latch_carriage,
        south_latch_carriage,
    )


def latch_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(latch_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-20.6, 20.6))
    return carriage


def plate_and_fixed_latch_body():
    sleeve_bushing_1 = s3d.transform(sleeve_bushing("sleeve_bushing_1"), z=50.8)
    sleeve_bushing_2 = s3d.transform(sleeve_bushing("sleeve_bushing_2"), x=45.72, z=50.8)
    sleeve_bushing_3 = s3d.transform(sleeve_bushing("sleeve_bushing_3"), x=-45.72, y=-45.72, z=50.8)
    sleeve_bushing_4 = s3d.transform(sleeve_bushing("sleeve_bushing_4"), x=45.72, y=-45.72, z=50.8)
    sleeve_bushing_5 = s3d.transform(sleeve_bushing("sleeve_bushing_5"), x=45.72, y=45.72, z=50.8)
    sleeve_bushing_6 = s3d.transform(sleeve_bushing("sleeve_bushing_6"), y=-45.72, z=50.8)
    sliding_latch_8 = s3d.transform(sliding_latch("sliding_latch_8"), z=103.12)
    mounting_plate_piece = s3d.transform(mounting_plate("mounting_plate"), z=50.8)
    sleeve_bushing_7 = s3d.transform(sleeve_bushing("sleeve_bushing_7"), x=-45.72, y=45.72, z=50.8)
    sleeve_bushing_8 = s3d.transform(sleeve_bushing("sleeve_bushing_8"), y=45.72, z=50.8)
    sleeve_bushing_9 = s3d.transform(sleeve_bushing("sleeve_bushing_9"), x=-45.72, z=50.8)
    return s3d.group(
        "plate_and_fixed_latch",
        sleeve_bushing_1,
        sleeve_bushing_2,
        sleeve_bushing_3,
        sleeve_bushing_4,
        sleeve_bushing_5,
        sleeve_bushing_6,
        sliding_latch_8,
        mounting_plate_piece,
        sleeve_bushing_7,
        sleeve_bushing_8,
        sleeve_bushing_9,
    )


def latch_carriage_body(name):
    latch_piece = s3d.transform(sliding_latch(f"{name}_piece"), z=-39.61)
    return s3d.group(name, latch_piece)


def sleeve_bushing(name):
    ob = s3d.extrude(name, s3d.circle(30.48), 25.4, both=True)
    s3d.hole(ob, 20.95)
    return s3d.at(ob)


def sliding_latch(name, width=33.02, thickness=5.08, height=206.15):
    half = width / 2
    ztop = height / 2
    shoulder_top = 1.42
    shoulder_bottom = -26.52
    stem = 5.08
    loop_top = -30.72
    loop_bottom = -81.45
    tip = -ztop
    outline = s3d.poly(
        [
            (-stem, ztop - 8),
            (-stem / 2, ztop),
            (stem / 2, ztop),
            (stem, ztop - 8),
            (stem, shoulder_top),
            (half, shoulder_top),
            (half, shoulder_bottom),
            (stem, shoulder_bottom),
            (stem, loop_top),
            (8.5, -37),
            (10, -48),
            (10, -64),
            (8.5, -76),
            (stem, loop_bottom),
            (stem, tip + 8),
            (stem / 2, tip),
            (-stem / 2, tip),
            (-stem, tip + 8),
            (-stem, loop_bottom),
            (-8.5, -76),
            (-10, -64),
            (-10, -48),
            (-8.5, -37),
            (-stem, loop_top),
            (-stem, shoulder_bottom),
            (-half, shoulder_bottom),
            (-half, shoulder_top),
            (-stem, shoulder_top),
            (-stem, ztop - 8),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    eye = s3d.extrude("eye_tool", s3d.ellipse(12, 38), thickness + 2, both=True)
    eye = s3d.at(eye, x=0, y=-56)
    plate = s3d.cut(plate, eye)
    return s3d.at(plate, rx=90)


def mounting_plate(name, w=152.4, d=152.4, t=25.4, bore_d=30.48):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(3, 3, w * 0.3, d * 0.3))
    return plate
