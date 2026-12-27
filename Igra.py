package com.allo.slyshish

import android.app.Activity
import android.os.Bundle
import android.content.Intent
import android.speech.RecognizerIntent
import android.speech.tts.TextToSpeech
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import android.view.Gravity
import android.graphics.Color
import java.util.Locale

class MainActivity : Activity(), TextToSpeech.OnInitListener {

    private lateinit var speechText: TextView
    private lateinit var tts: TextToSpeech

    private var dialogMode = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        tts = TextToSpeech(this, this)

        val layout = LinearLayout(this)
        layout.orientation = LinearLayout.VERTICAL
        layout.gravity = Gravity.CENTER
        layout.setPadding(30, 30, 30, 30)
        layout.setBackgroundColor(Color.rgb(18, 18, 18))

        val title = TextView(this)
        title.text = "АЛЛО, СЛЫШИШЬ?"
        title.textSize = 28f
        title.setTextColor(Color.WHITE)
        title.gravity = Gravity.CENTER

        speechText = TextView(this)
        speechText.text = "Я готов слушать"
        speechText.textSize = 18f
        speechText.setTextColor(Color.LTGRAY)
        speechText.gravity = Gravity.CENTER
        speechText.setPadding(20, 40, 20, 40)

        val listenButton = Button(this)
        listenButton.text = "🎙 ГОВОРИТЬ"

        listenButton.setOnClickListener {
            listen()
        }

        layout.addView(title)
        layout.addView(speechText)
        layout.addView(listenButton)

        setContentView(layout)
    }

    override fun onInit(status: Int) {
        if (status == TextToSpeech.SUCCESS) {
            tts.language = Locale("ru", "RU")
        }
    }

    private fun speak(text: String) {
        speechText.text = text

        tts.speak(
            text,
            TextToSpeech.QUEUE_FLUSH,
            null,
            "allo_response"
        )
    }

    private fun listen() {
        val intent = Intent(
            RecognizerIntent.ACTION_RECOGNIZE_SPEECH
        )

        intent.putExtra(
            RecognizerIntent.EXTRA_LANGUAGE_MODEL,
            RecognizerIntent.LANGUAGE_MODEL_FREE_FORM
        )

        intent.putExtra(
            RecognizerIntent.EXTRA_LANGUAGE,
            "ru-RU"
        )

        intent.putExtra(
            RecognizerIntent.EXTRA_PROMPT,
            "Слушаю тебя..."
        )

        try {
            startActivityForResult(intent, 100)
        } catch (e: Exception) {
            speak("Распознавание речи недоступно")
        }
    }

    @Deprecated("Deprecated in Android API")
    override fun onActivityResult(
        requestCode: Int,
        resultCode: Int,
        data: Intent?
    ) {
        super.onActivityResult(requestCode, resultCode, data)

        if (requestCode == 100 &&
            resultCode == RESULT_OK &&
            data != null
        ) {
            val results = data.getStringArrayListExtra(
                RecognizerIntent.EXTRA_RESULTS
            )

            val command = results?.firstOrNull()?.lowercase()

            if (command != null) {
                speechText.text = "Ты сказал: $command"
                processCommand(command)
            }
        }
    }

    private fun processCommand(command: String) {

        when {
            command.contains("привет") -> {
                speak("Привет! Я Алло, слышишь. Чем помочь?")
            }

            command.contains("как дела") -> {
                speak("Всё отлично. Я готов работать.")
            }

            command.contains("сколько времени") ||
            command.contains("который час") -> {
                val time = java.text.SimpleDateFormat(
                    "HH:mm",
                    Locale.getDefault()
                ).format(java.util.Date())

                speak("Сейчас $time")
            }command.contains("открой youtube") ||
            command.contains("открой ютуб") -> {
                openApp(
                    "com.google.android.youtube",
                    "YouTube"
                )
            }

            command.contains("открой браузер") ||
            command.contains("открой chrome") -> {
                openApp(
                    "com.android.chrome",
                    "Chrome"
                )
            }

            command.contains("включи музыку") -> {
                val intent = Intent(
                    Intent.ACTION_VIEW,
                    android.net.Uri.parse(
                        "https://music.youtube.com"
                    )
                )

                startActivity(intent)
                speak("Открываю музыку")
            }

            command.contains("домой") -> {
                val intent = Intent(
                    Intent.ACTION_MAIN
                )

                intent.addCategory(
                    Intent.CATEGORY_HOME
                )

                startActivity(intent)
                speak("Возвращаюсь на главный экран")
            }

            command.contains("режим диалога") -> {
                dialogMode = true
                speak("Режим диалога включён")
            }

            command.contains("выключи диалог") ||
            command.contains("стоп") -> {
                dialogMode = false
                speak("Хорошо. Останавливаюсь")
            }

            command.contains("кто ты") -> {
                speak("Я Алло, слышишь. Твой голосовой помощник")
            }

            else -> {
                speak("Я пока не знаю такую команду")
            }
        }
    }

    private fun openApp(
        packageName: String,
        appName: String
    ) {
        val intent = packageManager
            .getLaunchIntentForPackage(packageName)

        if (intent != null) {
            startActivity(intent)
            speak("Открываю $appName")
        } else {
            speak("$appName не найден на устройстве")
        }
    }

    override fun onDestroy() {
        if (::tts.isInitialized) {
            tts.stop()
            tts.shutdown()
        }

        super.onDestroy()
    }
}<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission
        android:name="android.permission.RECORD_AUDIO" />

    <uses-permission
        android:name="android.permission.INTERNET" />

    <application
        android:theme="@style/Theme.AlloSlyshish"
        android:label="Алло, слышишь"
        android:allowBackup="false"
        android:supportsRtl="true">

        <activity
            android:name=".MainActivity"
            android:exported="true">

            <intent-filter>
                <action android:name="android.intent.action.MAIN" />

                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>

        </activity>

    </application>

</manifest>
