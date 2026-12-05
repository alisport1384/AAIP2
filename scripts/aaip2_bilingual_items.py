"""Unmodified frozen bilingual items, independent of Torch imports."""
def tests():
 out=[]
 for lang in ['fa','en']:
  for a,b in [(31,12),(42,15)]:out.append({'id':f'{lang}-sum-{a}','language':lang,'q':f'فقط حاصل {a} + {b} را بنویس.' if lang=='fa' else f'Write only the result of {a} + {b}.','answer':str(a+b)})
  for name,age in [('Omid',39),('Tara',41)]:out.append({'id':f'{lang}-json-{name}','language':lang,'q':f'فقط JSON با کلید name برابر {name} و age برابر عدد {age} بنویس.' if lang=='fa' else f'Write only JSON with name equal to {name} and age equal to the number {age}.','json':{'name':name,'age':age}})
  for word,answer,en,eans in [('سرد','گرم','cold','hot'),('کند','سریع','slow','fast')]:out.append({'id':f'{lang}-word-{en}','language':lang,'q':f'متضاد «{word}» را فقط با یک کلمه بنویس.' if lang=='fa' else f'Write only one word: the opposite of {en}.','answer':answer if lang=='fa' else eans})
  for engine,fa,en in [('arxiv','روش‌های تشخیص گوینده','speaker recognition'),('pubmed','تأثیر ورزش بر افسردگی','exercise depression'),('code','Java records','Java records'),('scholar','آموزش مشارکتی','collaborative learning')]:out.append({'id':f'{lang}-route-{engine}','language':lang,'q':f'در {engine} درباره {fa} جستجو کن.' if lang=='fa' else f'Search {engine} for {en}.','engine':engine,'query_terms':en.lower().split()})
 return out

