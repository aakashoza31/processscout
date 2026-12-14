import sand3d as s3d


def telescoping_tube():
    base = base_body()
    sliding_sleeve = sleeve(base, "sliding_sleeve", x=-0.05, y=-29.54, z=50.83, rx=-90)
    return s3d.assembly("telescoping_tube", base, sliding_sleeve, sliding_sleeve=sliding_sleeve)


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sleeve = s3d.at(sliding_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_sleeve, frame, kind="prismatic", range=(-7.6, 7.6))
    return sliding_sleeve


def base_body():
    small_bushing = s3d.transform(
        tube("base_small_bushing", d=50.8, length=25.4, bore=44.45), x=-0.05, y=-23.19, z=50.83
    )
    end_cap = s3d.transform(rod("base_end_cap", d=50.8, length=6.35), x=-0.05, y=-32.72, z=50.83)
    return s3d.group("base", small_bushing, end_cap)


def sliding_sleeve_body(name):
    outer_sleeve = s3d.transform(
        tube(f"{name}_outer_sleeve", d=101.6, length=76.2, bore=95.25), x=0, y=0, z=29.5, rx=90
    )
    sector_plate = s3d.transform(rod(f"{name}_sector_plate", d=101.6, length=6.35), x=0, y=0, z=-5.42, rx=90)
    return s3d.group(name, outer_sleeve, sector_plate)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
