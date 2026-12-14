import sand3d as s3d
import math


def folding_panel_hinge():
    fixed_panel = fixed_panel_body()
    swinging_panel = panel(fixed_panel, "swinging_panel", x=413.32, y=-19.92, z=2.59, rx=90)
    return s3d.assembly("folding_panel_hinge", fixed_panel, swinging_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_panel = s3d.at(swinging_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_panel, frame, kind="continuous")
    return swinging_panel


def fixed_panel_body():
    pivot_bushing_piece = pivot_bushing("fixed_panel_pivot_bushing_piece")
    s3d.transform(pivot_bushing_piece, x=-415.2, y=-453.08, z=269.8)
    sheet_panel_piece = sheet_panel("fixed_panel_sheet_panel_piece")
    s3d.transform(sheet_panel_piece, x=286.32, y=234.08, z=1.32)
    stepped_sleeve_piece = stepped_sleeve("fixed_panel_stepped_sleeve")
    s3d.transform(stepped_sleeve_piece, x=-415.2, y=-468.95, z=269.8)
    hollow_pivot_shaft_piece = hollow_pivot_shaft("fixed_panel_hollow_pivot_shaft")
    s3d.transform(hollow_pivot_shaft_piece, x=-415.2, y=-195.9, z=269.8)
    spacer_tube_piece = spacer_tube("fixed_panel_spacer_tube")
    s3d.transform(spacer_tube_piece, x=-414.2, y=97.47, z=272.41)
    flanged_bushing_piece = flanged_bushing("fixed_panel_flanged_bushing")
    s3d.transform(flanged_bushing_piece, x=-415.2, y=62.54, z=269.8, rx=180)
    return s3d.group(
        "fixed_panel",
        pivot_bushing_piece,
        sheet_panel_piece,
        stepped_sleeve_piece,
        hollow_pivot_shaft_piece,
        spacer_tube_piece,
        flanged_bushing_piece,
    )


def swinging_panel_body(name):
    piece = sheet_panel(f"{name}_piece")
    s3d.transform(piece, x=5.74, y=126.88, z=-254, rx=90, rz=87.98)
    return s3d.group(name, piece)


def pivot_bushing(name, bore=3.17, d=15.85, length=19.05):
    return tube(name, d=d, length=length, bore=bore)


def sheet_panel(name):
    return s3d.extrude(name, s3d.rect(254.0, 508.0), 2.54, both=True)


def stepped_sleeve(name, large_d=6.39, large_len=25.4, small_d=3.17, small_len=12.7, large_bore=3.85, small_bore=2.22):
    large = s3d.tube(name, large_d, large_bore, large_len)
    s3d.at(large, rx=90, y=6.35)
    small = s3d.tube(name, small_d, small_bore, small_len)
    s3d.at(small, rx=90, y=19.05)
    s3d.join(large, small)
    return large


def hollow_pivot_shaft(name, bore=12.95, d=19.05, length=508):
    return tube(name, d=d, length=length, bore=bore)


def spacer_tube(name, bore=4.57, d=7.92, length=76.2):
    return tube(name, d=d, length=length, bore=bore)


def flanged_bushing(name, bore_d=5.59, bore_len=11.94, barrel_d=19.05, barrel_len=20.32, stem_d=12.95, stem_len=12.7):
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(barrel_d), barrel_len, both=True), rx=90, y=-5.71)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_len, both=True), rx=90, y=9.52)
    part = s3d.join(barrel, stem)
    main_bore = s3d.at(s3d.extrude("main_bore", s3d.circle(8.13), 19.81, both=True), rx=90, y=-5.97)
    offset_bore = s3d.at(s3d.extrude("offset_bore", s3d.circle(7.92), 20.32, both=True), rx=90, x=1, y=-5.71, z=-2.61)
    end_bore = s3d.at(s3d.extrude("end_bore", s3d.circle(bore_d), bore_len, both=True), rx=90, y=9.91)
    s3d.cut(part, main_bore, offset_bore, end_bore)
    return part


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)
