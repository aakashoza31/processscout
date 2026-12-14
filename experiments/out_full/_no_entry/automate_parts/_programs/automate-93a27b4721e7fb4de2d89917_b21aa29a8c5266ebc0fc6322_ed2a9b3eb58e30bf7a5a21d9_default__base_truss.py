import math

import sand3d as s3d


def base_truss_alone():
    b0 = base_truss_body()
    return s3d.assembly("base_truss_alone", b0)


def base_truss_body():
    return s3d.group(
        "base_truss_body",
        s3d.transform(base_truss("base_truss"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def base_truss(name, w=95, d=140, t=8, rail=6, corner=3, web=3, lip=5, groove_top=1.5):
    low = -t / 2
    ledge = low + web
    side = stepped_rail(name, w, d, t, rail, web, lip, groove_top)
    frame = s3d.join(side, s3d.transform(s3d.copy(side), mirror="x"))
    end = s3d.at(s3d.extrude("end", s3d.rect(w, web), web), y=(d - web) / 2, z=low)
    s3d.join(frame, end, s3d.transform(s3d.copy(end), mirror="y"))
    span = w - 2 * corner
    run = d / 2 - corner
    brace = diagonal(span, run, web, low)
    other = s3d.transform(s3d.copy(brace), mirror="x")
    s3d.join(
        frame,
        brace,
        other,
        s3d.transform(s3d.copy(brace), mirror="y"),
        s3d.transform(s3d.copy(other), mirror="y"),
    )
    envelope = s3d.extrude("outline", s3d.rect(w, d, r=corner), t, both=True)
    return s3d.intersect(frame, envelope)


def stepped_rail(name, w, d, t, rail, web, lip, groove_top):
    low = -t / 2
    ledge = low + web
    profile = s3d.poly(
        [
            (w / 2 - rail, low),
            (w / 2, low),
            (w / 2, t / 2),
            (w / 2 - lip, t / 2),
            (w / 2 - lip, groove_top),
            (w / 2 - web, groove_top),
            (w / 2 - web, ledge),
            (w / 2 - rail, ledge),
        ]
    )
    return s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)


def diagonal(span, run, web, low):
    length = math.hypot(span, run)
    angle = -math.degrees(math.atan2(span, run))
    return s3d.at(s3d.extrude("brace", s3d.rect(web, length), web), y=run / 2, z=low, rz=angle)
