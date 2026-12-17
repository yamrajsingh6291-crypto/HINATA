package com.hinata.ai

import android.app.Activity
import android.os.Bundle
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.view.Gravity
import android.widget.LinearLayout
import android.widget.TextView

class SettingsActivity : Activity() {

    private val cyan = Color.rgb(0, 230, 255)

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        window.statusBarColor = Color.rgb(5, 10, 28)
        window.navigationBarColor = Color.rgb(5, 10, 28)

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setPadding(24, 25, 24, 25)
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(
                    Color.rgb(4, 8, 28),
                    Color.rgb(12, 18, 48),
                    Color.rgb(35, 8, 55)
                )
            )
        }

        fun addItem(value: String) {
            val item = TextView(this).apply {
                text = value
                textSize = 16f
                gravity = Gravity.CENTER
                setTextColor(Color.WHITE)
                setPadding(16, 18, 16, 18)
                background = GradientDrawable().apply {
                    setColor(Color.rgb(20, 30, 65))
                    setStroke(2, cyan)
                    cornerRadius = 20f
                }
            }

            val params = LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
            )
            params.setMargins(0, 9, 0, 9)
            root.addView(item, params)
        }

        val title = TextView(this).apply {
            text = "H I N A T A"
            textSize = 28f
            gravity = Gravity.CENTER
            setTextColor(cyan)
        }

        val heading = TextView(this).apply {
            text = "⚙  SYSTEM SETTINGS"
            textSize = 21f
            gravity = Gravity.CENTER
            setTextColor(Color.WHITE)
            setPadding(10, 25, 10, 25)
        }

        root.addView(title)
        root.addView(heading)

        addItem("🤖  AI Assistant: HINATA")
        addItem("🌐  Language: Hindi / Hinglish")
        addItem("🎙  Voice: Settings")
        addItem("💙  Theme: Cyberpunk")
        addItem("ℹ️  Version: 1.0")

        setContentView(root)
    }
}
