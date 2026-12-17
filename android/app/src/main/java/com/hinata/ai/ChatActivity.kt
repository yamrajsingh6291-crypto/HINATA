package com.hinata.ai

import android.app.Activity
import android.os.Bundle
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.view.Gravity
import android.widget.*

class ChatActivity : Activity() {

    private val cyan = Color.rgb(0, 230, 255)
    private lateinit var messages: LinearLayout
    private lateinit var input: EditText

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        window.statusBarColor = Color.rgb(5, 10, 28)
        window.navigationBarColor = Color.rgb(5, 10, 28)

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(18, 20, 18, 15)
            setBackgroundColor(Color.rgb(5, 10, 28))
        }

        val title = TextView(this).apply {
            text = "H I N A T A  ✦"
            textSize = 25f
            gravity = Gravity.CENTER
            setTextColor(cyan)
            setPadding(10, 15, 10, 15)
        }

        messages = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
        }

        val scroll = ScrollView(this).apply {
            addView(messages)
        }

        input = EditText(this).apply {
            hint = "Message HINATA..."
            setHintTextColor(Color.LTGRAY)
            setTextColor(Color.WHITE)
            textSize = 16f
            setSingleLine(true)
            setPadding(15, 12, 15, 12)
            background = GradientDrawable().apply {
                setColor(Color.rgb(20, 30, 55))
                setStroke(2, cyan)
                cornerRadius = 25f
            }
        }

        val send = Button(this).apply {
            text = "SEND"
            setTextColor(Color.WHITE)
            setOnClickListener {
                val message = input.text.toString().trim()
                if (message.isNotEmpty()) {
                    addMessage("YOU", message, Color.WHITE)
                    addMessage(
                        "HINATA",
                        "Message received! Mera AI brain abhi connect hona baaki hai. 💙",
                        cyan
                    )
                    input.text.clear()
                }
            }
        }

        val bottom = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            addView(input, LinearLayout.LayoutParams(0, 58, 1f))
            addView(send)
        }

        root.addView(title)
        root.addView(scroll, LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f
        ))
        root.addView(bottom)

        setContentView(root)

        addMessage("HINATA", "Hello! Main HINATA hoon. Kya baat karein? 💙", cyan)
    }

    private fun addMessage(sender: String, message: String, color: Int) {
        val item = TextView(this).apply {
            text = "$sender\n$message"
            textSize = 16f
            setTextColor(color)
            setPadding(14, 12, 14, 12)
            background = GradientDrawable().apply {
                setColor(Color.rgb(20, 30, 55))
                cornerRadius = 18f
            }
        }

        val params = LinearLayout.LayoutParams(
            LinearLayout.LayoutParams.MATCH_PARENT,
            LinearLayout.LayoutParams.WRAP_CONTENT
        )
        params.setMargins(0, 8, 0, 8)
        messages.addView(item, params)
    }
}
