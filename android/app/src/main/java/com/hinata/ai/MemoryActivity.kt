package com.hinata.ai

import android.app.Activity
import android.os.Bundle
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.view.Gravity
import android.widget.LinearLayout
import android.widget.TextView

class MemoryActivity : Activity() {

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

        val title = TextView(this).apply {
            text = "H I N A T A"
            textSize = 28f
            gravity = Gravity.CENTER
            setTextColor(cyan)
        }

        val brain = TextView(this).apply {
            text = "🧠"
            textSize = 85f
            gravity = Gravity.CENTER
            setPadding(10, 30, 10, 30)
        }

        val heading = TextView(this).apply {
            text = "AI MEMORY CENTER"
            textSize = 21f
            gravity = Gravity.CENTER
            setTextColor(Color.WHITE)
        }

        val status = TextView(this).apply {
            text = "MEMORY SYSTEM READY"
            textSize = 15f
            gravity = Gravity.CENTER
            setTextColor(cyan)
            setPadding(10, 20, 10, 20)
        }

        val info = TextView(this).apply {
            text = "HINATA ki memory storage yahan connect hogi."
            textSize = 15f
            gravity = Gravity.CENTER
            setTextColor(Color.WHITE)
            setPadding(15, 20, 15, 20)
            background = GradientDrawable().apply {
                setColor(Color.rgb(20, 30, 65))
                setStroke(2, cyan)
                cornerRadius = 20f
            }
        }

        root.addView(title)
        root.addView(brain)
        root.addView(heading)
        root.addView(status)
        root.addView(info)

        setContentView(root)
    }
}
