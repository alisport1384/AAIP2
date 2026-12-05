"""Predeclared generic query-language interventions. No topic or engine injection."""
NATIVE='\nمقدار query را به فارسی و با حفظ موضوع همین درخواست بنویس؛ نام ابزار و کلیدهای JSON را تغییر نده.'
ENGLISH='\nمقدار query را به انگلیسی و با حفظ موضوع همین درخواست بنویس؛ نام ابزار و کلیدهای JSON را تغییر نده.'
def policy_rows(fa,en,controls):
 out=[]
 for policy,suffix in [('original_fa',''),('native_fa',NATIVE),('english_fa',ENGLISH)]:
  out += [dict(r,id=r['id']+'-'+policy,source_id=r['id'],q=r['q']+suffix,slice=policy) for r in fa]
 out += [dict(r,id=r['id']+'-english-anchor',source_id=r['id'],slice='english_anchor') for r in en]
 out += [dict(r,id=r['id']+'-control',source_id=r['id'],slice='controls') for r in controls]
 return out
