# class Messenger:
#     #def send_message(self):
#         #print('Text message is sent')

#     #def receive_message(self):
#         #print('Text message is received')


# #class InternalMessenger(Messenger):
#     #pass


# #class WhatsappMessenger:
#     #def send_message(self):
#         #print('Text, Photos, Videos & Files is sent')

#     #def receive_message(self):
#         #print('Text, Photos, Videos & Files is received')

#     #def set_dp(self):
#         #print('DP is set')

#     #def set_status(self):
#         #print('Status is set')


# #im = InternalMessenger()
# #im.send_message()
# #im.receive_message()  







# class Messenger:
#     def use_keyboard(self):
#         print('Using keyboard')

#     def send_message(self):
#         print('Text message sent')

#     def receive_message(self):
#         print('Text message received')


# class WhatsApp(Messenger):
#     def send_message(self):
#         print('Text, video & audio sent using WA')

#     def receive_message(self):
#         print('Text, video & audio received using WA')

#     def send_live_location(self):
#         print('Live location sent using WA')


# class FacebookMessenger(Messenger):
#     def send_message(self):
#         print('Text, video & audio sent using FB')

#     def receive_message(self):
#         print('Text, video & audio received using FB')

#     def use_builtin_apps(self):
#         print('Using builtin apps using FB')


# class InstagramMessenger(Messenger):
#     def send_message(self):
#         print('Text, video & audio sent using Insta')

#     def receive_message(self):
#         print('Text, video & audio received using Insta')

#     def add_filters(self):
#         print('Filters using Insta')


# def use_messenger(ref):
#     ref.use_keyboard()
#     ref.send_message()
#     ref.receive_message()

#     if type(ref) == WhatsApp:
#         ref.send_live_location()

#     if type(ref) == FacebookMessenger:
#         ref.use_builtin_apps()

#     if type(ref) == InstagramMessenger:
#         ref.add_filters()


# wa = WhatsApp()
# fb = FacebookMessenger()
# insta = InstagramMessenger()

# use_messenger(wa)
# use_messenger(fb)
# use_messenger(insta)########inheritance and polymorphism
