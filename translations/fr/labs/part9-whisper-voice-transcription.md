![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 9 : transcription vocale avec Whisper et Foundry Local

> **Objectif:** Utiliser un modèle Whisper local pour convertir un enregistrement audio en texte, puis comparer la transcription avec ce qui a été dit.

## Présentation

Dans les travaux pratiques précédents, vous avez envoyé du texte à un modèle de chat. Ici, vous utiliserez plutôt un modèle de reconnaissance vocale : il prend un enregistrement et renvoie les mots qu’il reconnaît.

Les exemples Python, JavaScript et C# se chargent `whisper-medium` via Foundry Local et transcrivent les fichiers sur votre appareil. La première exécution peut nécessiter une connexion Internet pour télécharger les dépendances du SDK et le modèle.

---

## Objectifs d’apprentissage

À la fin de ce travail pratique, vous saurez :

- Expliquer la différence entre la génération par chat et la reconnaissance vocale.
- Préparer un modèle audio et exécuter un exemple de transcription dans la langue de votre choix.
- Comparer une transcription à sa source et repérer les erreurs de reconnaissance.
- Décrire les différentes approches de traitement des fichiers audio longs utilisées par les exemples.

---

## Prérequis

Terminez [Partie 2 : exploration approfondie du SDK Foundry Local](part2-foundry-local-sdk.md) et [Partie 3 : SDK et API](part3-sdk-and-apis.md). Choisissez une piste correspondant à une langue et vérifiez que votre appareil dispose de suffisamment d’espace disque pour le modèle.

| Piste | Environnement d’exécution | Exemple |
|-------|---------|--------|
| Python | Python 3.11–3.14 pour les exigences de l’atelier | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 ou version ultérieure | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Remarque:** La disponibilité du modèle, sa taille de téléchargement et le matériel compatible peuvent varier. Les exemples demandent l’ `whisper-medium` alias ; le SDK sélectionne une variante disponible. L’exemple C# détecte également les fournisseurs d’exécution et les enregistre si nécessaire.

---

## Fonctionnement de la transcription

Imaginez le modèle comme une personne qui écoute et prend des notes. Un enregistrement est transmis au modèle vocal, qui produit une transcription. Contrairement aux exemples de chat, cette tâche ne commence pas par un message utilisateur destiné à un modèle conversationnel.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Les exemples créent un élément audio à partir du chemin du fichier et l’envoient à un `AudioSession`. Les trois exemples demandent une transcription en anglais. C# traite les segments vocaux diffusés en continu en interne, puis affiche la transcription complète de chaque fichier ou segment.

| Étape | Exemple Python | Exemple JavaScript | Exemple C# exemple |
|------|---------------|-------------------|-----------|
| Sélectionner un modèle | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Le préparer | `model.download()` et `model.load()` | `model.download()` et `model.load()` | `model.DownloadAsync()` et `model.LoadAsync()` |
| Transcrire | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Lire le texte | `transcription_text(response)` extrait le texte des éléments de réponse | Rechercher l’ `speechResult` élément et lire `result.text` | L’exemple concatène les `SpeechSegmentItem.Text` valeurs |

> **Remarque:** [Les conseils audio de Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) présentent les sessions audio natives et les éléments audio. L’exemple Python gère également le texte dans les `MessageItem` réponses.

---

## Exercice 1 - Préparer l’audio

Vous pouvez utiliser un court enregistrement WAV de votre choix ou générer les six enregistrements Zava de l’atelier. Le générateur utilise `pyttsx3` et une voix de synthèse vocale installée sur le système ; la procédure Windows documentée utilise SAPI5. La voix générée et les caractéristiques audio dépendent de la machine.

À la racine du dépôt, créez un environnement Python et générez les fichiers. Si vous disposez déjà d’un fichier WAV adapté, vous pouvez ignorer cette étape.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Dépannage:** Un moteur vocal système fonctionnel et une voix sont nécessaires. Si la génération échoue, utilisez plutôt votre propre fichier WAV PCM court. Le générateur ignore les fichiers d’exemple existants qui ne sont pas vides.

Les fichiers sont écrits dans `samples/audio/`:

| Fichier | Scénario |
|------|----------|
| `zava-customer-inquiry.wav` | Une question à propos d’une perceuse sans fil |
| `zava-product-review.wav` | Un avis sur de la peinture d’intérieur |
| `zava-support-call.wav` | Une demande d’assistance concernant une caisse à outils |
| `zava-project-planning.wav` | La planification d’un projet de terrasse |
| `zava-workshop-setup.wav` | La description d’un atelier |
| `zava-full-project-walkthrough.wav` | Une visite guidée plus longue d’un projet de rénovation |

Les mots attendus se trouvent dans `samples/audio/generate_samples.py`. Gardez-les à portée de main pour vérifier ce que le modèle a entendu.

### Comprendre votre fichier WAV

Un fichier WAV est un conteneur audio. **PCM** est une méthode de stockage du son non compressé dans ce conteneur. La **fréquence d’échantillonnage** correspond au nombre de mesures sonores par seconde : 16 kHz signifie 16 000 mesures par seconde. **Mono** signifie qu’il y a un seul canal audio.

Pour commencer, essayez un court enregistrement clairement prononcé, en WAV PCM 16 kHz, mono, 16 bits. Il s’agit d’un format d’entrée pratique pour les tests, et non d’une garantie de compatibilité ou de précision. Les exemples ne rééchantillonnent pas explicitement votre entrée. Python lit les fichiers WAV PCM à l’aide du module standard `wave` de Python. JavaScript et C# lisent les blocs RIFF du WAV pour repérer son format et ses données audio, même lorsque des blocs supplémentaires sont présents.

Vous pouvez inspecter les propriétés d’un fichier WAV PCM à l’aide du module standard `wave` de Python. À la racine du dépôt, remplacez le chemin d’exemple par celui de votre fichier si nécessaire :

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

La même commande fonctionne dans PowerShell ; conservez les barres obliques dans la chaîne Python. Un échantillon de 16 bits a une largeur de deux octets. Cette vérification indique les propriétés de base ; elle ne garantit pas que le modèle acceptera l’audio ni qu’il le transcrira avec précision. Si `wave` ne parvient pas à ouvrir votre enregistrement, exportez un fichier WAV PCM compatible et réessayez.

---

## Exercice 2 - Exécuter un exemple

Chaque exemple accepte un chemin de fichier. Sans chemin, il recherche tous les fichiers `zava-*.wav` dans `samples/audio/`. Commencez par un court enregistrement afin de vérifier le résultat avant d’en essayer un plus long.

### Python

Installez les exigences dans l’environnement Python de votre choix, puis exécutez l’exemple depuis la racine du dépôt :

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

Dans PowerShell, les chemins équivalents utilisent des barres obliques inverses :

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Le programme télécharge le modèle s’il n’est pas déjà en cache, le charge, affiche le texte reconnu, puis ferme sa session audio. Pour les fichiers de plus de 30 secondes, il crée des segments WAV PCM temporaires et concatène leurs transcriptions. Il nettoie le répertoire temporaire à la fin du contexte des segments et décharge le modèle et ferme le gestionnaire dans un `finally` bloc.

### JavaScript

Installez les dépendances depuis le répertoire JavaScript, puis exécutez l’exemple depuis la racine du dépôt :

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Dans PowerShell, utilisez les mêmes commandes avec `javascript\foundry-local-whisper.mjs` et `samples\audio\zava-customer-inquiry.wav` dans la dernière commande.

L’exemple crée un `AudioSession`, définit la langue de la requête sur `"en"`, puis affiche le texte de l’élément `speechResult` . Il libère les ressources de la session et du gestionnaire, puis décharge le modèle dans `finally`; il ne démarre pas de service web.

### C#

Exécutez le projet existant depuis la racine du dépôt. `whisper` sélectionne cet exercice dans le routeur de commandes du projet :

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Le chemin équivalent dans PowerShell est :

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

L’exemple crée un `AudioSession`natif, définit la langue sur `"en"` à l’aide de `RequestOptions`, puis active le streaming. Il collecte le `SpeechSegmentItem` texte avant d’afficher la transcription. La session est libérée et le modèle déchargé une fois le traitement réussi.

> **Dépannage:** Si le modèle est absent du catalogue ou ne peut pas être chargé, vérifiez votre appareil, votre environnement d’exécution, l’espace disque disponible et l’installation de Foundry Local. Le premier téléchargement du modèle peut prendre plusieurs minutes.

---

## Exercice 3 - Suivre le code

Suivez maintenant le parcours de l’enregistrement, de la sélection du modèle jusqu’à la transcription. Les extraits ci-dessous proviennent des exemples existants et ne sont pas des programmes autonomes ; exécutez les fichiers de l’exercice 2 pour inclure leur initialisation et leur nettoyage.

### Commencer par un modèle

En Python, l’alias est le nom convivial utilisé pour rechercher le modèle dans le catalogue :

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

L’exemple complet vérifie si le modèle est absent, le télécharge si nécessaire, puis le charge. Cette préparation rend le modèle disponible pour une session audio.

### Ajouter une requête

L’exemple Python représente un enregistrement ou un segment sous forme d’élément audio. Cet extrait utilise un `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` identifie le fichier à transcrire. L’exemple complet crée et ferme la requête dans un gestionnaire de contexte, comme indiqué ensuite.

### Traiter la requête

La session gère l’opération de transcription. Le `audio_chunks()` gestionnaire de contexte fournit le chemin d’origine pour un fichier court ou les chemins des segments temporaires pour un enregistrement plus long ; les gestionnaires de contexte des requêtes et des réponses libèrent leurs ressources après utilisation :

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Les options de session demandent une transcription en anglais. L’assistant lit les trames WAV avec `wave` et nettoie son répertoire temporaire à la fin du contexte, y compris en cas d’exception. L’assistant de l’exemple `transcription_text()` concatène le texte provenant des `SpeechResultItem` et des `TextItem` réponses, ainsi que des `TextItem` parties d’un `MessageItem`. Il génère une erreur si aucun élément de texte de transcription n’est renvoyé.

### Comparer la session JavaScript

L’exemple JavaScript utilise également une session native. Cet extrait suppose que `AudioSession`, `Request`et `Item` sont importés et que le modèle est déjà chargé :

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

Le `audioPath` désigne le fichier WAV court d’origine ou l’un des segments temporaires pour un enregistrement plus long. L’exemple complet crée une session et la réutilise pour chaque fichier ou segment.

### Comparer la session C# session

L’exemple C# utilise également une session native, mais demande des résultats en streaming. Son assistant rassemble chaque segment dans une transcription au lieu d’afficher les segments à mesure de leur arrivée. Cet extrait suppose que la session a déjà été créée et que le streaming est activé :

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

L’assistant complet renvoie `transcript.ToString()`. La libération des éléments de réponse, de la réponse finale et de la session libère leurs ressources.

---

## Exercice 4 - Comparer les enregistrements courts et longs

Commencez par comparer la transcription courte au texte du générateur. Portez une attention particulière aux noms de produits, aux nombres et aux termes techniques. Le résultat du modèle peut varier ; une transcription plausible n’est donc pas nécessairement exacte.

Lors d’un test sous Windows x64 avec le SDK JavaScript 2.5.0, un enregistrement court a produit du texte, mais les noms de produits ont été mal reconnus ; aucune durée audio n’a été renvoyée. Le temps écoulé affiché par l’exemple correspond au temps de traitement, et non à la durée de l’enregistrement.

Essayez ensuite un enregistrement plus long et notez les différences entre les implémentations :

| Piste | Approche du dépôt pour les enregistrements longs |
|-------|---------------------------------------|
| Python | Utilise `wave` pour lire les trames WAV PCM, écrit des segments temporaires pour les fichiers de plus de 30 secondes et concatène leurs transcriptions. |
| JavaScript | Repère les blocs de format et de données d’un WAV PCM, écrit des segments temporaires pour les fichiers de plus de 30 secondes et concatène leurs transcriptions. |
| C# | Repère les blocs de format et de données d’un WAV PCM et utilise des segments temporaires de 30 secondes avant de concaténer les résultats. |

> **Important:** Le découpage en segments ne garantit pas une transcription complète. Lors d’un test sous Windows x64, les exemples Python et JavaScript `whisper-medium` ont atteint la fin du long enregistrement, mais ont omis des passages importants. Une comparaison sur 15 secondes a permis de récupérer une plus grande partie de cet enregistrement, mais a manqué davantage de mots dans deux autres. Vérifiez la transcription entière par rapport à la source, et pas seulement son début et sa fin. Les résultats peuvent varier selon le modèle et l’appareil.

Les outils de découpage en segments JavaScript et C# prennent en charge les fichiers WAV PCM non compressés avec des échantillons de 8, 16, 24 ou 32 bits ; ils rejettent les formats mal formés ou non pris en charge. La prise en charge des formats audio compressés, MP3 et M4A n’est pas établie par les exemples de ce dépôt. Les trois exemples nettoient les fichiers de segments temporaires après le traitement, y compris lorsque la transcription échoue. N’utilisez que des enregistrements que vous êtes autorisé à traiter.

### Essayer les exemples par lot

Une fois qu’un fichier court fonctionne, exécutez l’exemple de votre choix **sans argument de fichier** depuis la racine du dépôt. Il détecte tous les fichiers `zava-*.wav` présents, y compris la visite guidée plus longue si elle existe :

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Dans PowerShell, utilisez `python python\foundry-local-whisper.py` ou `node javascript\foundry-local-whisper.mjs`; la commande C# est identique. Ces commandes peuvent prendre beaucoup de temps : n’exécutez que la piste que vous souhaitez explorer.

### Comparer avec ce que vous avez entendu

1. Choisissez un court exemple et trouvez son `text` dans `samples/audio/generate_samples.py`. Lisez le texte original tout en écoutant l’enregistrement.
2. Comparez la transcription avec ce texte. Notez un nom de produit, un nombre ou un terme technique que le modèle a correctement reconnu, et un autre qu’il a manqué. S’il n’y a aucune erreur, essayez un autre enregistrement.
3. Si vous avez configuré une autre piste linguistique, exécutez le **même WAV** avec celle-ci et comparez les omissions et la formulation. Les différences peuvent provenir du chemin de requête ou de la variante du modèle ; il s’agit d’un exercice d’observation, et non d’un test de parité.
4. Transcrivez éventuellement `zava-full-project-walkthrough.wav` explicitement. Repérez les messages de segments dans la piste choisie, puis vérifiez le début, une limite apparente et la fin en les comparant à l’original. Arrêtez-vous et recherchez la cause du problème si le traitement échoue ; une sortie réussie ne garantit pas une couverture complète.

> **Conseil:** Un segment est une courte portion d’un enregistrement. Les trois exemples découpent les longs fichiers audio à intervalles fixes de 30 secondes, et non aux limites des phrases ; des mots ou du contexte proches d’une coupure peuvent donc être perdus ou modifiés.

### Questions à examiner

1. Quels mots le modèle a-t-il mal entendus, et comment pourriez-vous les vérifier ?
2. Quelles informations risquent d’être perdues lorsqu’une phrase traverse la limite d’un segment ?
3. Pourquoi une transcription peut-elle nécessiter une vérification humaine avant d’être partagée ?

---

## Exercice 5 - Expérimenter et résoudre les problèmes

Modifiez légèrement votre entrée et observez le résultat. Une pièce calme, une élocution claire et un enregistrement court permettent de vérifier plus facilement si le pipeline fonctionne.

1. **Enregistrez une courte phrase:** Enregistrez un fichier WAV PCM avec votre outil habituel, examinez ses propriétés comme dans l’exercice 1, puis indiquez son chemin à l’un des exemples. Comparez la transcription à votre phrase.
2. **Changez de sujet:** Essayez un autre exemple Zava ou votre propre enregistrement autorisé. Vérifiez si les noms et les nombres sont reconnus de manière fiable.
3. **Utilisez le texte dans une tâche de chat:** Après avoir vérifié la transcription et corrigé ses erreurs, collez-en un court extrait dans un exemple de chat de la partie 3 et demandez un résumé. Comparez le résumé à la transcription ; il peut introduire d’autres erreurs.

Si le résultat ne correspond pas à vos attentes, servez-vous du symptôme pour déterminer la prochaine étape :

| Symptôme | Éléments à vérifier |
|---------|---------------|
| Fichier introuvable ou aucun exemple disponible | Exécutez la commande depuis la racine du dépôt, vérifiez le chemin et l’extension, ou générez les fichiers WAV d’exemple dans l’exercice 1. |
| Échec du téléchargement ou du chargement du modèle | Vérifiez la connectivité pour le téléchargement initial, l’espace disque disponible, la version du runtime et la prise en charge du périphérique. La sortie C# # indique également l’état de la configuration du fournisseur d’exécution. |
| Impossible de lire ou de segmenter le fichier WAV | Vérifiez son format et sa durée ; exportez-le en WAV PCM non compressé et réessayez. |
| Transcription vide ou inexacte | Essayez un enregistrement court et clair en anglais, vérifiez le paramètre de langue et comparez le résultat à l’original. Python signale une erreur si sa réponse ne contient aucun élément de texte transcrit. |
| La sortie longue semble incomplète | Comparez la transcription complète à la source. Essayez des enregistrements plus courts ou des segments plus courts préparés manuellement, puis vérifiez également ces résultats ; rien ne garantit que les segments plus courts soient complets. |

---

## Points clés à retenir

Vous êtes passé d’une invite textuelle à une entrée audio tout en conservant l’inférence en local. Le catalogue aide toujours à trouver et à charger un modèle, mais la transcription utilise des API spécifiques à l’audio.

Les exemples du dépôt utilisent différents chemins de requête audio et différentes méthodes de gestion des fichiers longs. Comparez leurs résultats au lieu de supposer qu’ils offrent une précision ou une couverture équivalentes.

| Concept | À retenir |
|---------|------------------|
| Préparation du modèle | Sélectionner, télécharger si nécessaire, puis charger `whisper-medium`. |
| Langue | Les trois exemples demandent l’anglais. Vérifiez toujours la sortie. |
| Traitement audio | Les trois segmentent les fichiers WAV PCM longs ; Python utilise `wave`, tandis que JavaScript et C# localisent les blocs de format RIFF et de données. |
| Vérification | La parité sur les fichiers audio longs et la précision de la transcription n’ont pas été établies. |

---

## Ressources

- [Microsoft Learn : Transcrire des fichiers audio avec Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn : Intégrer les SDK d’inférence](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK Python Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Étape suivante

Passez à [Partie 10 : Utiliser des modèles personnalisés ou Hugging Face](part10-custom-models.md) pour découvrir comment intégrer un autre modèle à Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->