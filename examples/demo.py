from translation_memory import TranslationMemoryPlatform
p=TranslationMemoryPlatform()
p.add_segment('Hello world.','Hola mundo.')
print(p.translate('Hello world.'))
print(p.report_text())
