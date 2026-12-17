package com.hinata.ai

import android.app.Activity
import android.os.Bundle
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.view.Gravity
import android.widget.LinearLayout
import android.widget.TextView
import android.content.Intent

class MainActivity : Activity() {

    private val cyan = Color.rgb(0, 230, 255)
    private val white = Color.WHITE

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        window.statusBarColor = Color.rgb(5, 10, 28)
        window.navigationBarColor = Color.rgb(5, 10, 28)

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(24, 35, 24, 25)
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(
                    Color.rgb(4, 8, 28),
                    Color.rgb(12, 18, 48),
                    Color.rgb(35, 8, 55)
                )
            )
        }

        fun text(value: String, size: Float, color: Int): TextView {
            return TextView(this).apply {
                text = value
                textSize = size
                setTextColor(color)
                gravity = Gravity.CENTER
                typeface = Typeface.create("sans-serif", Typeface.NORMAL)
                setPadding(8, 12, 8, 12)
            }
        }

        root.addView(text("H I N A T A", 30f, cyan))
        root.addView(text("YOUR FUTURISTIC AI COMPANION", 11f, white))

        root.addView(
            text("✦", 100f, cyan)
        )

        root.addView(text("Hello! Main HINATA hoon 💙", 22f, white))
        root.addView(text("Tumhari AI assistant — Always ready", 14f, cyan))

        val buttons = listOf(
            "✧  START CHAT",
            "🎙  VOICE MODE",
            "🧠  AI MEMORY",
            "⚙  SETTINGS"
        )

        buttons.forEach { label ->
            val button = TextView(this).apply {
                text = label
                textSize = 16f
                if (label.contains("START CHAT")) {
                    setOnClickListener {
                        startActivity(Intent(this@MainActivity, ChatActivity::class.java))
                    }
                }

                if (label.contains("SETTINGS")) {
                    setOnClickListener {
                        startActivity(Intent(this@MainActivity, SettingsActivity::class.java))
                    }
                }

                if (label.contains("AI MEMORY")) {
                    setOnClickListener {
                        startActivity(Intent(this@MainActivity, MemoryActivity::class.java))
                    }
                }

                if (label.contains("VOICE MODE")) {
                    setOnClickListener {
                        startActivity(Intent(this@MainActivity, VoiceActivity::class.java))
                    }
                }
                gravity = Gravity.CENTER
                setTextColor(white)
                setPadding(16, 17, 16, 17)
                background = GradientDrawable().apply {
                    setColor(Color.rgb(20, 30, 65))
                    setStroke(2, cyan)
                    cornerRadius = 22f
                }
            }

            val params = LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
            )
            params.setMargins(0, 9, 0, 9)
            root.addView(button, params)
        }

        root.addView(
            text("SYSTEM ONLINE  •  HINATA v1.0", 11f, cyan)
        )

        setContentView(root)
    }
}
