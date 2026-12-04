with open(r'home_port\launcher\smali_classes2\com\android\systemui\shared\launcher\ActivityOptionsCompat.smali', 'r', encoding='utf-8') as f:
    text = f.read()

# Make makeRemoteAnimation try-catch or safe
print('Read ActivityOptionsCompat:', len(text))