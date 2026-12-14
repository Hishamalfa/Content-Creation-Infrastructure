# Scripts: الفكرة والبحث والسكريبت

المجلد ده أول مرحلة في أي فيديو: تجيب الفكرة، تجمع معلومات صح، وتحولها لسكريبت.

## الأدوات

| الأداة | بتعمل إيه | الرخصة | محلي ولا API | الرابط |
|---|---|---|---|---|
| Ollama | بيشغّل موديلات لغات كبيرة على جهازك، وده اللي بيولّد الأفكار والسكريبت | MIT | محلي | https://github.com/ollama/ollama |
| llama.cpp | نفس الفكرة بس أخف وأسرع على الأجهزة الضعيفة | MIT | محلي | https://github.com/ggml-org/llama.cpp |
| Transformers | مكتبة بايثون لتشغيل موديلات نص وصوت وصور من Hugging Face | Apache-2.0 | محلي | https://github.com/huggingface/transformers |
| LangChain | إطار لربط الموديل بالملفات والبحث والأدوات | MIT | محلي | https://github.com/langchain-ai/langchain |
| CrewAI | بتعمل فريق وكلاء، كل واحد له دور (باحث، كاتب، مراجع) | MIT | محلي | https://github.com/crewAIInc/crewAI |
| Unsloth | تدريب وتخصيص موديل على أسلوبك بسرعة وذاكرة أقل | Apache-2.0 | محلي | https://github.com/unslothai/unsloth |
| SearXNG | محرك بحث بتشغله على جهازك ويجمع نتائج من محركات تانية بدون مفتاح API | AGPL-3.0 | محلي | https://github.com/searxng/searxng |
| browser-use | وكيل بيفتح المتصفح ويقرأ صفحات ويجمع معلومات | MIT | محلي (محتاج موديل) | https://github.com/browser-use/browser-use |
| Crawl4AI | بيسحب صفحات ويب ويحولها لماركداون جاهز للموديل | Apache-2.0 | محلي | https://github.com/unclecode/crawl4ai |
| Trafilatura | بيستخرج نص المقال من صفحة ويب ويشيل القوائم والإعلانات | Apache-2.0 | محلي | https://github.com/adbar/trafilatura |
| MarkItDown | بيحوّل PDF وWord وPowerPoint لماركداون تقدر تقرأه وتعدّل فيه | MIT | محلي | https://github.com/microsoft/markitdown |
| LanguageTool | تصحيح إملائي ونحوي محلي، وفيه دعم للعربي | LGPL-2.1 | محلي | https://github.com/languagetool-org/languagetool |

## القوالب

- `prompts/01_افكار.md`: قالب سؤال توليد الأفكار.
- `prompts/02_بحث.md`: قالب ترتيب البحث.
- `prompts/03_سكريبت.md`: قالب كتابة السكريبت.
- `01_generate_ideas.py`: بياخد موضوعك ويطلع أفكار من موديل محلي.
- `02_research_notes.py`: بيسحب نص صفحة ويب ويحفظه ملف ملاحظات.
- `03_write_script.py`: بيحوّل ملف الملاحظات لسكريبت مقسّم مشاهد.

## التشغيل

```bash
# 1) نزّل Ollama من موقعه الرسمي، وبعدها نزّل موديل:
ollama pull qwen2.5:7b

# 2) أفكار
python3 Scripts/01_generate_ideas.py "صمامات الضغط في خطوط الهواء"

# 3) بحث
python3 Scripts/02_research_notes.py "https://example.com/article" --out Scripts/output/notes.md

# 4) سكريبت
python3 Scripts/03_write_script.py Scripts/output/notes.md --minutes 4
```

المخرجات بتتحفظ في `Scripts/output/` وهو مستثنى من جيت هاب.
