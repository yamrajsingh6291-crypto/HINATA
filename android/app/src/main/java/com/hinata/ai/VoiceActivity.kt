package com.hinata.ai

import android.app.Activity
import android.os.Bundle
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.view.Gravity
import android.widget.LinearLayout
import android.widget.TextView

class VoiceActivity : Activity() {

    private val cyan = Color.rgb(0, 230, 255)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        window.statusBarColor = Color.rgb(5, 10, 28)
        window.navigationBarColor = Color.rgb(5, 10, 28)

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(24, 30, 24, 25)
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(
                    Color.rgb(4, 8, 28),
                    Color.rgb(12, 18, 48),
                    Color.rgb(35, 8, 55)
                )
            )
        }

        val title = TextView(this).apply {
            text = "H I N A T A"
            textSize = 28f
            gravity = Gravity.CENTER
            setTextColor(cyan)
        }

        val orb = TextView(this).apply {
            text = "◉"
            textSize = 115f
            gravity = Gravity.CENTER
            setTextColor(cyan)
            setPadding(10, 35, 10, 35)
        }

        val status = TextView(this).apply {
            text = "VOICE SYSTEM READY"
            textSize = 17f
            gravity = Gravity.CENTER
            setTextColor(Color.WHITE)
            typeface = Typeface.DEFAULT_BOLD
            setPadding(10, 20, 10, 10)
        }

        val instruction = TextView(this).apply {
            text = "Tap the microphone to start listening"
            textSize = 14f
            gravity = Gravity.CENTER
            setTextColor(cyan)
            setPadding(10, 10, 10, 25)
        }

        val mic = TextView(this).apply {
            text = "🎙  ACTIVATE VOICE"
            textSize = 17f
            gravity = Gravity.CENTER
            setTextColor(Color.WHITE)
            setPadding(25, 18, 25, 18)
            background = GradientDrawable().apply {
                setColor(Color.rgb(20, 30, 65))
                setStroke(2, cyan)
                cornerRadius = 25f
            }
            setOnClickListener {
                status.text = "VOICE INPUT WILL BE CONNECTED NEXT"
            }
        }

        root.addView(title)
        root.addView(orb)
        root.addView(status)
        root.addView(instruction)
        root.addView(mic)

        setContentView(root)
    }
}
