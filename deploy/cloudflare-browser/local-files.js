// Read user-selected GGUF files locally. Nothing in this module uploads them.
export async function validateLocalFiles(core,critic){
 if(!core||!critic)throw Error('هر دو فایل هسته و نقاد را از دستگاه انتخاب کن؛ دانلود خودکار جایگزین نمی‌شود.');
 for(const [file,size,label] of [[core,396704608,'هسته'],[critic,2309728,'نقاد']]){
  if(file.size!==size)throw Error(`اندازهٔ فایل ${label} درست نیست. فایل کامل ${label} را انتخاب کن، نه بخش‌های core.part یا فایل SHA.`);
  const head=new Uint8Array(await file.slice(0,4).arrayBuffer());
  if(String.fromCharCode(...head)!=='GGUF')throw Error(`فایل ${label} با فرمت GGUF مطابقت ندارد.`);
 }
 return {core,critic};
}
