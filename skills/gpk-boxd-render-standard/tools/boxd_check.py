"""Box D V1 export/readback adapter. Requires existing Pillow; no auto-install."""
import argparse, hashlib, io, json
from pathlib import Path
from PIL import Image
SPEC="BOX_D_GPK_RENDER_GUARD_V1"
SOURCE_BLOB="308c1a29d9ec7df8e084dceb90f8f90d1724e9b0"
GATES=tuple("D"+str(i) for i in range(1,8))
ORDER=("REJECT","CONFLICT","DELTA","HOLD","PASS")
def evaluate(path, width, height, review=None):
    if type(width) is not int or type(height) is not int or min(width,height)<=0:
        raise ValueError("positive integer dimensions required")
    raw=Path(path).read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    with Image.open(io.BytesIO(raw)) as im:
        im.load()
        w,h=im.size
    geometry="PASS" if (w,h)==(width,height) else "DELTA"
    gates={g:"HOLD" for g in GATES}
    preflight="HOLD"
    review_state="HOLD"
    if review is not None:
        if (not isinstance(review,dict) or review.get("sha256")!=digest
            or review.get("spec_blob")!=SOURCE_BLOB):
            review_state="CONFLICT"
        else:
            supplied=review.get("gates")
            if (isinstance(supplied,dict) and set(supplied)==set(GATES)
                and all(isinstance(v,str) and v in ORDER for v in supplied.values())
                and review.get("preflight") in ("PASS","HOLD","CONFLICT","REJECT")
                and isinstance(review.get("reviewer"),str) and review["reviewer"].strip()
                and isinstance(review.get("renderer"),str) and review["renderer"].strip()
                and review["reviewer"]!=review["renderer"]):
                gates=supplied
                preflight=review["preflight"]
                review_state="PASS"
            else:
                review_state="HOLD"
    readback=min([review_state,*gates.values()],key=ORDER.index)
    overall=min([preflight,readback,geometry],key=ORDER.index)
    return dict(spec_id=SPEC,spec_blob=SOURCE_BLOB,object=Path(path).name,
                sha256=digest,bytes=len(raw),dimensions=[w,h],requested=[width,height],
                geometry=geometry,preflight=preflight,gates=gates,readback=readback,
                failed_gates=[g for g in GATES if gates[g]!="PASS"],
                review_binding=review_state,overall=overall,
                canon_promotion_allowed=False,publication_authority=False,
                authority_created=False,topps_rights="NOT_ASSERTED",
                note="Review identity and visual judgments are supplied, not authenticated. Human promotion separate.")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image")
    p.add_argument("--width",required=True,type=int)
    p.add_argument("--height",required=True,type=int)
    p.add_argument("--review",type=Path)
    a=p.parse_args()
    result=evaluate(a.image,a.width,a.height,json.loads(a.review.read_text()) if a.review else None)
    print(json.dumps(result,indent=2))
    return 0 if result["overall"]=="PASS" else 1
if __name__=="__main__":
    raise SystemExit(main())
